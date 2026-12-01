"""Nonprompt pass / fail migration: MC closure of the ParticleNet pass fraction of the fake-rate method
(docs/PLAN_ParticleNet.md step 6.2; user decision 2026-12-01, option (a)).

The nonprompt template is loose-not-tight (LNT) data weighted by the fake rates. Its pass fraction assumes that the
LR_modified distribution of the LNT events, weighted, is that of the tight fakes. Tested here in simulation:

  tight:  Train_<CH> passSR (all leptons tight, the SR selection) of the fake samples, weight weight_genpu;
  LNT:    Train_<CH> allTight == 0 and nBJets >= 1 (the SR selection with >= 1 LNT lepton, classes.json lnt_b),
          weight weight_genpu x weight_fake (the nonprompt estimate applied to MC);
  samples TTLL_powheg + TTLJ_powheg (+ DY 2J with --with-dy), scores of tag v2_train (each event scored by the network
  of its test fold; the tight events are in no training class).

Per mass point and channel: the events with a score at the point's mA (= inside its template window), LR_modified with
the class fractions and threshold of SignalRegionStudy/results/json/pnet/2024/wp/<mp>.json, pass fractions f_T, f_LNT,
the closure k = f_T / f_LNT and the fail-side ratio (1 - f_T) / (1 - f_LNT), statistical errors from the weighted
binomial variance (effective sizes). Pooled per network band: the windows of a band overlap and share events, so the
pooled numbers are a weighted mean of the per-point k (weights 1 / err^2), quoted with the smallest per-point error
(not 1 / sqrt(sum)); the proposed migration term per channel and band is max(|k - 1|, that error).

Outputs ParticleNet/results/2024/np_migration.{txt,json}. Environment NanoV15.

  python ParticleNet/python/checkNonpromptMigration.py [--with-dy]
"""
import argparse
import json
import os
from pathlib import Path

import numpy as np
import uproot

REPO = Path(__file__).resolve().parents[2]
OUT = Path(os.environ.get("SKNANO_OUT", "/mnt/SKNanoOutput_Run3"))
TRAIN = OUT / "TriLepton" / "Run1E2Mu_Run3Mu_TrainTree_TrainTest" / "2024"
SCORES = OUT / "ParticleNet" / "2024" / "scores" / "v2_train"
SRS = REPO / "SignalRegionStudy"
CHANNELS = {"SR1E2Mu": "1E2MU", "SR3Mu": "3MU"}
CLASSES = ("nonprompt", "diboson", "ttX")
TT = ["TTLL_powheg", "TTLJ_powheg"]
DY = ["DYto2E_2J_MLL10to50", "DYto2E_2J_MLL50toInf", "DYto2Mu_2J_MLL10to50", "DYto2Mu_2J_MLL50toInf",
      "DYto2Tau_2J_MLL10to50", "DYto2Tau_2J_MLL50toInf"]


def pick(arr_ma, arr_s, ma):
    out = np.full(len(arr_ma), np.nan)
    for i, (m, s) in enumerate(zip(arr_ma, arr_s)):
        k = np.nonzero(np.abs(np.asarray(m) - ma) < 1e-3)[0]
        if len(k):
            out[i] = s[k[0]]
    return out


def load(ch, samples):
    """{'tight'|'lnt': (weights, scores)} of the samples."""
    nt = f"Train_{CHANNELS[ch]}"
    parts = {"tight": [], "lnt": []}
    for smp in samples:
        fn = TRAIN / f"Skim_TriLep_{smp}.root"
        if not fn.exists():
            raise SystemExit(f"missing {fn}")
        f = uproot.open(fn)
        if nt not in [k.split(";")[0] for k in f.keys()] or f[nt].num_entries == 0:
            continue
        t = f[nt].arrays(["passSR", "allTight", "nBJets", "weight_genpu", "weight_fake"], library="np")
        sf = uproot.open(SCORES / fn.name)
        sc = sf[nt].arrays(["score_mA"] + [f"score_{c}" for c in ("signal",) + CLASSES], library="np")
        if len(sc["score_mA"]) != len(t["passSR"]):
            raise SystemExit(f"score friend misaligned: {SCORES / fn.name} {nt}")
        sel_t = t["passSR"].astype(bool)
        sel_l = (t["allTight"] == 0) & (t["nBJets"] >= 1)
        parts["tight"].append((t["weight_genpu"][sel_t], {k: v[sel_t] for k, v in sc.items()}))
        parts["lnt"].append((t["weight_genpu"][sel_l] * t["weight_fake"][sel_l], {k: v[sel_l] for k, v in sc.items()}))
    out = {}
    for k, v in parts.items():
        out[k] = (np.concatenate([p[0] for p in v]), {f: np.concatenate([p[1][f] for p in v]) for f in v[0][1]})
    return out


def lr(sc, ma, w):
    s = {c: pick(sc["score_mA"], sc[f"score_{c}"], ma) for c in ("signal",) + CLASSES}
    den = s["signal"] + sum(w[c] * s[c] for c in CLASSES)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(den > 0, s["signal"] / den, 0.0) * np.where(np.isfinite(den), 1.0, np.nan)


def frac(w, x, thr):
    """Pass fraction in the window (finite x), its error (weighted binomial) and the effective size."""
    m = np.isfinite(x)
    w, x = w[m], x[m]
    s0 = w.sum()
    if s0 <= 0:
        return float("nan"), float("nan"), 0.0
    p = x >= thr
    f = w[p].sum() / s0
    var = (np.sum(w[p] ** 2) * (1 - f) ** 2 + np.sum(w[~p] ** 2) * f ** 2) / s0 ** 2
    neff = s0 ** 2 / np.sum(w ** 2)
    return float(f), float(np.sqrt(var)), float(neff)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--with-dy", action="store_true", help="add DY 2J to the fake samples")
    a = ap.parse_args()
    samples = TT + (DY if a.with_dy else [])
    pcfg = json.load(open(SRS / "configs" / "chain.json"))["particlenet"]
    bands = pcfg["bands"]
    mps = pcfg["masspoints"]
    res = {"samples": samples, "channels": {}}
    lines = [f"Nonprompt pass fraction closure in MC ({' + '.join(samples)}; checkNonpromptMigration.py)"]
    for ch in CHANNELS:
        data = load(ch, samples)
        rows = {}
        lines.append(f"\n{ch}: {'point':13s} {'f_T':>6s} {'+-':>6s} {'neff_T':>7s} {'f_LNT':>6s} {'+-':>6s} {'neff_L':>7s} "
                     f"{'k pass':>7s} {'+-':>6s} {'k fail':>7s}")
        for mp in mps:
            ma = float(mp.split("_MA")[1].replace("p", "."))
            wp = json.load(open(SRS / "results" / "json" / "pnet" / "2024" / "wp" / f"{mp}.json"))["channels"][ch]
            ft, et, nt = frac(data["tight"][0], lr(data["tight"][1], ma, wp["bg_weights"]), wp["threshold"])
            fl, el, nl = frac(data["lnt"][0], lr(data["lnt"][1], ma, wp["bg_weights"]), wp["threshold"])
            k = ft / fl
            ek = k * np.hypot(et / ft, el / fl) if ft > 0 else float("nan")
            kf = (1 - ft) / (1 - fl)
            band = next(b["name"] for b in bands if b["lo"] <= ma < b["hi"] or (ma == b["hi"] and b is bands[-1]))
            rows[mp] = {"mA": ma, "band": band, "f_tight": ft, "f_tight_err": et, "neff_tight": nt, "f_lnt": fl,
                        "f_lnt_err": el, "neff_lnt": nl, "k_pass": k, "k_pass_err": ek, "k_fail": kf}
            lines.append(f"{'':9s}{mp:13s} {ft:6.3f} {et:6.3f} {nt:7.0f} {fl:6.3f} {el:6.3f} {nl:7.0f} "
                         f"{k:7.3f} {ek:6.3f} {kf:7.3f}")
        pooled = {}
        for b in bands:
            r = [v for v in rows.values() if v["band"] == b["name"] and np.isfinite(v["k_pass_err"]) and v["k_pass_err"] > 0]
            wts = np.array([1 / v["k_pass_err"] ** 2 for v in r])
            k = float(np.sum(wts * [v["k_pass"] for v in r]) / wts.sum())
            emin = float(min(v["k_pass_err"] for v in r))
            fl = float(np.mean([v["f_lnt"] for v in r]))
            kf = (1 - k * fl) / (1 - fl)
            pooled[b["name"]] = {"k_pass": k, "k_pass_err_min": emin, "k_fail": kf, "n_points": len(r),
                                 "proposed_pass": max(abs(k - 1), emin)}
            lines.append(f"  band {b['name']:7s}: k pass {k:.3f} (min point error {emin:.3f}), k fail {kf:.3f}, "
                         f"proposed migration {max(abs(k - 1), emin):.3f} on pass ({len(r)} points)")
        res["channels"][ch] = {"points": rows, "bands": pooled}
    txt = "\n".join(lines)
    print(txt)
    rd = REPO / "ParticleNet" / "results" / "2024"
    tag = "_dy" if a.with_dy else ""
    (rd / f"np_migration{tag}.txt").write_text(txt + "\n")
    (rd / f"np_migration{tag}.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
