"""Datacards of the e e mu sideband SB_eemu (2E1MU/TTZ of TriLepton; user 2026-11-30: blinded-GoF measurement region of
the background model, B2G statistics recommendations). One card per observable.

  python SignalRegion/python/sbEEMu.py [--sf eemu|emm|mmm]

Input: SKNanoOutput/TriLepton/Run2E1Mu_HcToWABTagEff/2024/ (data MuonEG; lanes Central, Nonprompt(_El|_Mu)_Up/Down).
Processes (as the SR cards): nonprompt (data LNT x fake weight), WZ, ZZ, ttW, ttZ, ttH, tZq, conversion (DY 2J + TTG x the
e e mu ZG SF 0.648, TriLepton/results/2024/eemu.json), others (the remaining prompt MC). process 0 is a dummy signal
(1e-6 x ttZ; combine needs one), r = 0 frozen in every fit: the background-only model.
Nuisances: lumi_2024 1.016 and the normalization lnN of the SR cards (WZ 12%, ZZ 4.2%, ttW 12%, ttZ 7.5%, ttH 10%,
tZq 3.5%, others 50%), the conversion SF (its total uncertainty), nonprompt el / mu shapes (the fake-rate variation lanes);
**experimental uncertainties as lnN proxies**: the e e mu histograms exist only in the Central lane, so each experimental
shape nuisance of the SR1E2Mu card (v3, MHc130_MA90) with a normalization effect > 0.1% enters as an asymmetric lnN
(11 in practice: b tagging, electron ID / reco / trigger, muon ID, pileup, JES, JER) with its normalization effect per process in SR1E2Mu (the
electron terms counted once; e e mu has two electrons, so they are underestimated); autoMCStats 10.
Observables (binning: merged so that every bin has >= 15 expected events): m(ee), m(e e mu), pT of the non-Z lepton (the
muon), N_jets, N_b.
Output: SKNanoOutput/SignalRegionStudy/2024/SB_eemu/<observable>/{shapes.root,datacard.txt,yields.json}.
NanoV15 environment (ROOT).
"""
import argparse
import json
import math
import sys
from array import array
from pathlib import Path

import ROOT

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "TriLepton" / "python"))
import measConvSF as m  # noqa: E402

ROOT.gROOT.SetBatch(True)
TAG = "Run2E1Mu_HcToWABTagEff"
OUT = REPO / "SKNanoOutput" / "SignalRegionStudy" / "2024" / "SB_eemu"
SRCARD = REPO / "SKNanoOutput" / "SignalRegionStudy" / "2024" / "HcToWABTagEff_v3" / "templates" / "MHc130_MA90" / \
    "Baseline" / "mc-signal" / "2024" / "SR1E2Mu"
CH = "SBeemu_2024"
PROCS = {"ttZ": ["ttZtoLL_MLL50toInf", "ttZtoLL_MLL4to50"], "nonprompt": None, "WZ": ["WZto3LNu"], "ZZ": ["ZZto4L"],
         "ttW": ["ttWtoLNu"], "ttH": ["ttHtoNonbb_M125"], "tZq": ["tZq"], "conversion": m.DY2J + m.TTG}
USED = {s for v in PROCS.values() if v for s in v}
PROCS["others"] = [s for s in m.PROMPT if s not in USED]
NORM = {"WZ": 1.12, "ZZ": 1.042, "ttW": 1.12, "ttZ": 1.075, "ttH": 1.10, "tZq": 1.035, "others": 1.5}
OBS = {  # name: (histogram, initial rebin edges or None, x title)
    "pair_mass": ("pair_mass", list(range(60, 124, 4)), "m(e^{+}e^{-}) [GeV]"),
    "trilep_mass": ("trilep_mass", [80, 100, 120, 140, 160, 180, 200, 230, 260, 300], "m(ee#mu) [GeV]"),
    "nonZLep_pt": ("nonZLep_pt", [10, 15, 20, 25, 30, 40, 50, 60, 80, 100, 150, 300], "p_{T}(#mu) [GeV]"),
    "jets_size": ("jets_size", [2, 3, 4, 5, 6, 20], "N_{jets}"),
    "bjets_size": ("bjets_size", [1, 2, 3, 10], "N_{b jets}"),
}
MIN_EXP = 15.


def merged_edges(h, edges):
    """Merge the initial bins from the right until each has >= MIN_EXP events (h = total prediction, rebinned)."""
    e = list(edges)
    while True:
        r = h.Rebin(len(e) - 1, h.GetName() + "_m", array("d", e))
        small = [i for i in range(1, r.GetNbinsX() + 1) if r.GetBinContent(i) < MIN_EXP]
        if not small or len(e) <= 2:
            return e
        i = small[-1]
        del e[i if i < len(e) - 1 else i - 1]


def rebin(h, edges, name):
    lo, hi = edges[0], edges[-1]
    r = h.Rebin(len(edges) - 1, name, array("d", edges))
    # fold under / overflow into the edge bins (the observable range of the region)
    under = sum(h.GetBinContent(i) for i in range(0, h.FindBin(lo)))
    over = sum(h.GetBinContent(i) for i in range(h.FindBin(hi - 1e-6) + 1, h.GetNbinsX() + 2))
    r.SetBinContent(1, r.GetBinContent(1) + under)
    r.SetBinContent(r.GetNbinsX(), r.GetBinContent(r.GetNbinsX()) + over)
    r.SetBinContent(0, 0.)
    r.SetBinContent(r.GetNbinsX() + 1, 0.)
    r.SetDirectory(0)
    for i in range(1, r.GetNbinsX() + 1):  # combine cannot take negative bins
        if r.GetBinContent(i) <= 0:
            r.SetBinContent(i, 1e-4)
            r.SetBinError(i, max(r.GetBinError(i), 1e-4))
    return r


def exp_proxies():
    """{nuisance: {process: (kappa_down, kappa_up)}} from the SR1E2Mu v3 shapes (normalization effects)."""
    f = ROOT.TFile.Open(str(SRCARD / "shapes.root"))
    card = (SRCARD / "datacard.txt").read_text().splitlines()
    names = [l.split()[0] for l in card if len(l.split()) > 1 and l.split()[1] == "shape?" and "nonprompt" not in l]
    out = {}
    for n in names:
        out[n] = {}
        for p in PROCS:
            if p == "nonprompt":
                continue
            nom = f.Get(f"SR1E2Mu_2024/{p}_2024")
            up, dn = f.Get(f"SR1E2Mu_2024/{p}_2024_{n}Up"), f.Get(f"SR1E2Mu_2024/{p}_2024_{n}Down")
            if not nom or not up or not dn or nom.Integral() <= 0:
                continue
            ku, kd = up.Integral() / nom.Integral(), dn.Integral() / nom.Integral()
            if abs(ku - 1) > 1e-3 or abs(kd - 1) > 1e-3:
                out[n][p] = (kd, ku)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sf", default="eemu", choices=["eemu", "emm", "mmm"])
    a = ap.parse_args()
    m.IN = REPO / "SKNanoOutput" / "TriLepton" / TAG / m.ERA
    eemu = json.load(open(m.RES / "eemu.json"))["ZG"]["nominal"]
    inst = json.load(open(m.RES / "convsf.json"))
    sf, sfu = {"eemu": (eemu["sf"], eemu["total"]), "emm": (inst["1E2MU"]["nominal"]["sf"], inst["1E2MU"]["nominal"]["total"]),
               "mmm": (inst["3MU"]["nominal"]["sf"], inst["3MU"]["nominal"]["total"])}[a.sf]
    prox = exp_proxies()
    st = m.Store()
    path = lambda lane, var: f"2E1MU/TTZ/{lane}/{var}"
    summary = {}
    for obs, (var, edges, xt) in OBS.items():
        raw = {"data_obs": st.hist(["MuonEG"], path("Central", var))}
        for p, ss in PROCS.items():
            if p == "nonprompt":
                raw[p] = st.hist(["MuonEG"], path("Nonprompt", var))
                for fl in ("El", "Mu"):
                    for d in ("Up", "Down"):
                        raw[f"{p}_CMS_B2G25013_nonprompt_{fl.lower()}_2024{d}"] = st.hist(["MuonEG"], path(f"Nonprompt_{fl}_{d}", var))
            else:
                raw[p] = st.hist(ss, path("Central", var))
        raw["conversion"].Scale(sf)
        raw["dummy"] = raw["ttZ"].Clone(f"dummy_{obs}")  # negligible signal: combine needs one; r = 0 frozen in the fits
        raw["dummy"].Scale(1e-6)
        tot = raw["nonprompt"].Clone(f"tot_{obs}")
        for p in PROCS:
            if p != "nonprompt":
                tot.Add(raw[p])
        e = merged_edges(tot, edges)
        od = OUT / obs
        od.mkdir(parents=True, exist_ok=True)
        f = ROOT.TFile.Open(str(od / "shapes.root"), "RECREATE")
        d = f.mkdir(CH)
        d.cd()
        rates = {}
        for k, h in raw.items():
            r = rebin(h, e, k)
            r.Write(k)
            if k in PROCS or k in ("data_obs", "dummy"):
                rates[k] = r.Integral()
        f.Close()
        procs = ["dummy"] + list(PROCS)
        W = 26
        L = [f"# SB_eemu datacard (SignalRegion/python/sbEEMu.py), observable {obs} ({xt}), bins {e}",
             f"# conversion x {sf:.3f} ({a.sf} SF); process 0 = dummy (1e-6 x ttZ), r = 0 frozen in the fits: background-only model", "imax 1", "jmax *", "kmax *",
             "-" * 40, f"shapes * * shapes.root $CHANNEL/$PROCESS $CHANNEL/$PROCESS_$SYSTEMATIC", "-" * 40,
             f"bin {CH}", f"observation {rates['data_obs']:.1f}", "-" * 40,
             "bin".ljust(61) + "".join(CH.ljust(W) for _ in procs),
             "process".ljust(61) + "".join(p.ljust(W) for p in procs),
             "process".ljust(61) + "".join(str(i).ljust(W) for i in range(len(procs))),
             "rate".ljust(61) + "".join("-1".ljust(W) for _ in procs), "-" * 40]
        row = lambda n, t, vals: (n.ljust(52) + " " + t.ljust(8) + "".join(str(vals.get(p, "-")).ljust(W) for p in procs))
        L.append(row("lumi_2024", "lnN", {p: "1.016" for p in procs if p != "nonprompt"}))
        for p, k in NORM.items():
            L.append(row(f"CMS_B2G25013_Norm_{p}", "lnN", {p: f"{k:.3f}"}))
        L.append(row("CMS_B2G25013_Norm_conversion_SBeemu_2024", "lnN", {"conversion": f"{1 + sfu / sf:.3f}"}))
        for fl in ("el", "mu"):
            L.append(row(f"CMS_B2G25013_nonprompt_{fl}_2024", "shape", {"nonprompt": "1"}))
        for n, pv in prox.items():
            if pv:
                L.append(row(n, "lnN", {p: f"{kd:.4f}/{ku:.4f}" for p, (kd, ku) in pv.items()}))
        L.append(f"{CH} autoMCStats 10")
        (od / "datacard.txt").write_text("\n".join(L) + "\n")
        bk = [p for p in procs if p != "dummy"]
        summary[obs] = {"edges": e, "rates": rates, "data_over_pred": rates["data_obs"] / sum(rates[p] for p in bk)}
        json.dump(summary[obs], open(od / "yields.json", "w"), indent=1)
        print(f"{obs:12s} bins {len(e) - 1:2d} {e}  data {rates['data_obs']:.0f}  pred {sum(rates[p] for p in bk):.1f}")
    json.dump({"sf": [a.sf, sf, sfu], "observables": summary}, open(OUT / "summary.json", "w"), indent=1)


if __name__ == "__main__":
    main()
