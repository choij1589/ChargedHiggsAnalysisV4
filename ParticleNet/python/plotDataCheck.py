"""P5 data check of the ParticleNet nonprompt modelling (docs/PLAN_ParticleNet.md P5): the template variable
LR_modified of loose-not-tight (LNT) data in the SR against the TTLL LNT simulation the nonprompt class was trained on.

  python ParticleNet/python/plotDataCheck.py [--style an|pw]

Data:  SR_<CH>_Nonprompt of the data files of the scored production (MuonEG for 1E2MU, Muon0/1 for 3MU), weight `weight`
       (fake-rate weight of the nonprompt estimate, no prompt subtraction), friends of the band's score tag
       (SignalRegionStudy chain.json particlenet.scores.tags).
MC:    Train_<CH> of TTLL_powheg (the nonprompt class) and, for the composition, TTLJ_powheg and DY 2J
       (Run1E2Mu_Run3Mu_TrainTree_TrainTest), allTight == 0, nBJets >= 1 (classes.json lnt_b), weight
       weight_genpu x weight_fake (the P5 training selection), scored offline (scores/v2_train; each event by the
       network of its test fold, so not by a network that trained on it).
Per mass point and channel: the events with a score at the point's mA (= inside its template window), LR_modified =
s_sig / (s_sig + sum_i w_i s_i) with the class fractions w_i and threshold of results/json/pnet/2024/wp/<mp>.json.
Numbers: data and MC yields, fraction passing the WP (data vs MC), weighted KS distance of the shapes and its asymptotic
p-value (effective sizes), against TTLL alone and against TTLL + TTLJ + DY. Plots: data vs the MC stack normalized to the data yield, both channels summed, 10 bins in [0, 1],
dashed lines at the two channels' thresholds.
Outputs: ParticleNet/results/2024/datacheck.{txt,json}; plots ParticleNet/plots/<AN|PW>/2024/datacheck/LR_<mp>.
Environment NanoV15.
"""
import argparse
import glob
import json
import os
import sys
from pathlib import Path

import numpy as np
import ROOT
import uproot

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "Common" / "Tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import plotter  # noqa: E402
from metrics import weighted_ks  # noqa: E402

ROOT.gROOT.SetBatch(True)
ROOT.gErrorIgnoreLevel = ROOT.kWarning
OUT = Path(os.environ.get("SKNANO_OUT", "/mnt/SKNanoOutput_Run3"))
PROD = OUT / "TriLepton" / "Run1E2Mu_Run3Mu_SRTree_RunSyst_BTagEffHists_HcToWAObj" / "2024"
TRAIN = OUT / "TriLepton" / "Run1E2Mu_Run3Mu_TrainTree_TrainTest" / "2024"
# MC fakes: TTLL (the nonprompt training class, P5) and, for the composition test, TTLJ and DY 2J (bottom to top of the stack)
MC_GROUPS = {"DY": ["DYto2E_2J_MLL10to50", "DYto2E_2J_MLL50toInf", "DYto2Mu_2J_MLL10to50", "DYto2Mu_2J_MLL50toInf",
                    "DYto2Tau_2J_MLL10to50", "DYto2Tau_2J_MLL50toInf"],
             "TTLJ": ["TTLJ_powheg"], "TTLL": ["TTLL_powheg"]}
MC_LABEL = {"TTLL": "t#bar{t}#rightarrow 2l", "TTLJ": "t#bar{t}#rightarrow 1l", "DY": "DY+jets"}
MC_COLOR = {"TTLL": 0, "TTLJ": 1, "DY": 2}
SCORES = OUT / "ParticleNet" / "2024" / "scores"
SRS = REPO / "SignalRegionStudy"
CHANNELS = {"SR1E2Mu": ("1E2MU", ["MuonEG"]), "SR3Mu": ("3MU", ["Muon0", "Muon1"])}
CLASSES = ("nonprompt", "diboson", "ttX")
CH_LABEL = {"SR1E2Mu": "e#mu#mu", "SR3Mu": "#mu#mu#mu"}


def pick(arr_ma, arr_s, ma):
    """Score of each row at mA (NaN where the row has none: outside the window)."""
    out = np.full(len(arr_ma), np.nan)
    for i, (m, s) in enumerate(zip(arr_ma, arr_s)):
        k = np.nonzero(np.abs(np.asarray(m) - ma) < 1e-3)[0]
        if len(k):
            out[i] = s[k[0]]
    return out


def read_scores(path, ntuple):
    f = uproot.open(path)
    if ntuple not in [k.split(";")[0] for k in f.keys()]:
        return None
    return f[ntuple].arrays(["score_mA"] + [f"score_{c}" for c in ("signal",) + CLASSES], library="np")


def lr(sc, ma, w):
    s = {c: pick(sc["score_mA"], sc[f"score_{c}"], ma) for c in ("signal",) + CLASSES}
    return s["signal"] / (s["signal"] + sum(w[c] * s[c] for c in CLASSES))


def load_data(ch, tag):
    sub, pds = CHANNELS[ch]
    nt = f"SR_{sub}_Nonprompt"
    out = []
    for pd in pds:
        for fn in sorted(glob.glob(str(PROD / f"Skim_TriLep_{pd}_*.root"))):
            f = uproot.open(fn)
            if nt not in [k.split(";")[0] for k in f.keys()]:
                continue
            w = f[nt]["weight"].array(library="np")
            sc = read_scores(SCORES / tag / os.path.basename(fn), nt)
            if sc is None or len(sc["score_mA"]) != len(w):
                raise SystemExit(f"score friend missing or misaligned: {tag}/{os.path.basename(fn)} {nt}")
            out.append((w, sc))
    return out


def load_mc(ch, samples):
    """(weights, scores) of the loose-not-tight N_b >= 1 events (classes.json lnt_b; passSR is all-tight only)."""
    nt = f"Train_{CHANNELS[ch][0]}"
    ws, scs = [], []
    for smp in samples:
        fn = TRAIN / f"Skim_TriLep_{smp}.root"
        f = uproot.open(fn)
        if nt not in [k.split(";")[0] for k in f.keys()] or f[nt].num_entries == 0:
            continue
        t = f[nt].arrays(["allTight", "nBJets", "weight_genpu", "weight_fake"], library="np")
        sel = (t["allTight"] == 0) & (t["nBJets"] >= 1)
        sc = read_scores(SCORES / "v2_train" / fn.name, nt)
        if sc is None or len(sc["score_mA"]) != len(sel):
            raise SystemExit(f"score friend missing or misaligned: v2_train/{fn.name} {nt}")
        ws.append(t["weight_genpu"][sel] * t["weight_fake"][sel])
        scs.append({k: v[sel] for k, v in sc.items()})
    return np.concatenate(ws), {k: np.concatenate([s[k] for s in scs]) for k in scs[0]}


def hist(name, x, w, nb=10):
    h = ROOT.TH1D(name, "", nb, 0., 1.)
    h.SetDirectory(0)
    h.Sumw2()
    m = np.isfinite(x)
    if m.any():
        h.FillN(int(m.sum()), np.clip(x[m], 0., 1. - 1e-9).astype(np.float64), w[m].astype(np.float64))
    return h


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--style", default="an", choices=list(plotter.STYLES))
    a = ap.parse_args()
    pcfg = json.load(open(SRS / "configs" / "chain.json"))["particlenet"]
    tag_of = {mp: t for t, mps in pcfg["scores"]["tags"].items() for mp in mps}
    mc = {ch: {g: load_mc(ch, smps) for g, smps in MC_GROUPS.items()} for ch in CHANNELS}
    data_cache = {}
    res, lines = {}, ["P5 data check: LR_modified of loose-not-tight data vs LNT MC (ParticleNet/python/plotDataCheck.py)",
                      "pass = fraction of the yield at LR >= WP threshold; KS on the normalized shapes; 'all' = TTLL + TTLJ + DY",
                      f"{'point':13s} {'ch':8s} {'N_data':>6s} {'Sw_data':>7s} {'Sw_MC':>7s} {'fTTLL':>5s} {'pass_d':>6s} "
                      f"{'p_TTLL':>6s} {'p_all':>6s} {'KS_TTLL':>7s} {'p':>6s} {'KS_all':>6s} {'p':>6s}"]
    for mp in pcfg["masspoints"]:
        wp = json.load(open(SRS / "results" / "json" / "pnet" / "2024" / "wp" / f"{mp}.json"))
        ma = float(mp.split("MA")[1])
        tag = tag_of[mp]
        hd, hm, thr = None, {}, []
        res[mp] = {}
        for ch in CHANNELS:
            c = wp["channels"][ch]
            key = (ch, tag)
            if key not in data_cache:
                data_cache[key] = load_data(ch, tag)
            xd = np.concatenate([lr(sc, ma, c["bg_weights"]) for _, sc in data_cache[key]])
            wd = np.concatenate([w for w, _ in data_cache[key]])
            md = np.isfinite(xd)
            xd, wd = xd[md], wd[md]
            comp = {}
            for g, (wm, scm) in mc[ch].items():
                xm = lr(scm, ma, c["bg_weights"])
                mm = np.isfinite(xm)
                comp[g] = (xm[mm], wm[mm])
            xa = np.concatenate([comp[g][0] for g in comp])
            wa = np.concatenate([comp[g][1] for g in comp])
            xt, wt = comp["TTLL"]
            t = c["threshold"]
            frac = lambda x, w: float(w[x >= t].sum() / w.sum()) if w.sum() != 0 else float("nan")
            ks_t, p_t = weighted_ks(xd, np.abs(wd), xt, np.abs(wt))[:2]
            ks_a, p_a = weighted_ks(xd, np.abs(wd), xa, np.abs(wa))[:2]
            r = {"n_data": int(len(xd)), "sumw_data": float(wd.sum()), "sumw_mc": {g: float(comp[g][1].sum()) for g in comp},
                 "threshold": t, "pass_data": frac(xd, wd), "pass_ttll": frac(xt, wt), "pass_all": frac(xa, wa),
                 "ks_ttll": float(ks_t), "ks_p_ttll": float(p_t), "ks_all": float(ks_a), "ks_p_all": float(p_a)}
            res[mp][ch] = r
            lines.append(f"{mp:13s} {ch:8s} {len(xd):6d} {wd.sum():7.1f} {wa.sum():7.1f} {wt.sum() / wa.sum():5.2f} "
                         f"{r['pass_data']:6.3f} {r['pass_ttll']:6.3f} {r['pass_all']:6.3f} {ks_t:7.3f} {p_t:6.3f} "
                         f"{ks_a:6.3f} {p_a:6.3f}")
            h1 = hist(f"d_{mp}_{ch}", xd, wd)
            hd = h1 if hd is None else hd
            if h1 is not hd:
                hd.Add(h1)
            for g in comp:
                h2 = hist(f"m_{mp}_{ch}_{g}", *comp[g])
                if g in hm:
                    hm[g].Add(h2)
                else:
                    hm[g] = h2
            thr.append(t)
        scale = hd.Integral() / sum(h.Integral() for h in hm.values())
        for h in hm.values():
            h.Scale(scale)
        cfg = {"xTitle": "LR_{modified}", "yTitle": "Events / 0.1", "yHeadroom": 1.7, "rRange": (0., 2.),
               "rTitle": "Data / MC", "dataLabel": "Data, loose-not-tight",
               "caption": [f"m_{{A}} = {ma:g} GeV", "e#mu#mu + #mu#mu#mu"], "vlines": sorted(thr)}
        stack = [(MC_LABEL[g], hm[g], plotter.PALETTE_LONG[MC_COLOR[g]]) for g in MC_GROUPS]
        c = plotter.StackCanvas(hd, stack, cfg, style=a.style).draw()
        c.save(plotter.plot_dir("ParticleNet", a.style, "2024") / "datacheck"
               / f"LR_{mp}.{plotter.STYLES[a.style]['format']}")
    for which in ("ttll", "all"):
        allp = [v[f"ks_p_{which}"] for d in res.values() for v in d.values()]
        dpass = [v["pass_data"] - v[f"pass_{which}"] for d in res.values() for v in d.values()]
        lines.append(f"{which:5s}: KS p min {min(allp):.3f}, median {np.median(allp):.3f}, below 0.05: "
                     f"{sum(p < 0.05 for p in allp)} of {len(allp)}; pass_data - pass_MC: mean {np.mean(dpass):+.3f}, "
                     f"range {min(dpass):+.3f} to {max(dpass):+.3f}")
    txt = "\n".join(lines)
    print(txt)
    rd = REPO / "ParticleNet" / "results" / "2024"
    rd.mkdir(parents=True, exist_ok=True)
    (rd / "datacheck.txt").write_text(txt + "\n")
    (rd / "datacheck.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
