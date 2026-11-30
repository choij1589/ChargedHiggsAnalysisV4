"""Datacards of the e e mu sideband SB_eemu (region SB of TriLepton channel 2E1MU; user 2026-11-30: blinded-GoF
measurement region of the background model, B2G statistics recommendations), one card per observable, with the full
shape systematics of the SR cards.

  python SignalRegion/python/sbEEMu.py [--tag TAG] [--sf eemu|emm|mmm]

Input: SKNanoOutput/TriLepton/<TAG>/2024/ (default Run2E1Mu_SRTree_RunSyst_HcToWABTagEff, SKNano 1114328): the SB RNTuples
SB_2E1MU_<lane>. MC: SB_2E1MU_Central (field weight and the weight-only variations weight_<V>) and the event-loop lanes
SB_2E1MU_<V>; data (MuonEG): SB_2E1MU_Central (observed) and SB_2E1MU_Nonprompt (fake weight, weight_Nonprompt{Mu,El}_*).
Processes as the SR cards: nonprompt, WZ, ZZ, ttW, ttZ, ttH, tZq, conversion (DY 2J + TTG x the e e mu ZG SF,
TriLepton/results/2024/eemu.json), others (the remaining prompt MC), plus a dummy signal (1e-6 x ttZ; combine needs one,
r = 0 frozen in every fit: the background-only model).
Nuisances: the SR1E2Mu entries of SignalRegionStudy/configs/systematics.2024.json, except the signal-only ones; a shape
variation V is the RNTuple SB_2E1MU_<V> if it exists, else the weight field weight_<V> of the Central (MC) or Nonprompt
(data) RNTuple; the conversion normalization is the e e mu SF uncertainty; autoMCStats 5 (as the SR cards).
Observables (merged so that every bin has >= 15 expected events): m(ee) = mass1, m(e e mu) from the lepton four-vectors,
muon pT_corr, N_jets, N_b.
Output: SKNanoOutput/SignalRegionStudy/2024/SB_eemu/<observable>/{shapes.root,datacard.txt,yields.json}.
NanoV15 environment (ROOT, uproot, awkward).
"""
import argparse
import glob
import json
import sys
from pathlib import Path

import awkward as ak
import numpy as np
import ROOT
import uproot

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "TriLepton" / "python"))
import measConvSF as m  # noqa: E402

ROOT.gROOT.SetBatch(True)
OUT = REPO / "SKNanoOutput" / "SignalRegionStudy" / "2024" / "SB_eemu"
SYST = REPO / "SignalRegionStudy" / "configs" / "systematics.2024.json"
CH = "SBeemu_2024"
PROCS = {"ttZ": ["ttZtoLL_MLL50toInf", "ttZtoLL_MLL4to50"], "nonprompt": None, "WZ": ["WZto3LNu"], "ZZ": ["ZZto4L"],
         "ttW": ["ttWtoLNu"], "ttH": ["ttHtoNonbb_M125"], "tZq": ["tZq"], "conversion": m.DY2J + m.TTG}
USED = {s for v in PROCS.values() if v for s in v}
PROCS["others"] = [s for s in m.PROMPT if s not in USED]
OBS = {  # name: initial bin edges (merged to >= MIN_EXP expected events per bin), x title
    "pair_mass": (list(range(60, 124, 4)), "m(e^{+}e^{-}) [GeV]"),
    "trilep_mass": ([80, 100, 120, 140, 160, 180, 200, 230, 260, 300], "m(ee#mu) [GeV]"),
    "nonZLep_pt": ([10, 15, 20, 25, 30, 40, 50, 60, 80, 100, 150, 300], "p_{T}(#mu) [GeV]"),
    "jets_size": ([2, 3, 4, 5, 6, 20], "N_{jets}"),
    "bjets_size": ([1, 2, 3, 10], "N_{b jets}"),
}
MIN_EXP = 15.
FIELDS = ["mass1", "nJets", "nBJets", "lep_pt", "lep_eta", "lep_phi", "lep_mass", "lep_isMuon"]


def observables(a):
    """Observable arrays of an awkward record array of the SB RNTuple."""
    pt, eta, phi, mass = a["lep_pt"], a["lep_eta"], a["lep_phi"], a["lep_mass"]
    px, py, pz = pt * np.cos(phi), pt * np.sin(phi), pt * np.sinh(eta)
    e = np.sqrt(px ** 2 + py ** 2 + pz ** 2 + mass ** 2)
    m3 = np.sqrt(np.maximum(ak.sum(e, 1) ** 2 - ak.sum(px, 1) ** 2 - ak.sum(py, 1) ** 2 - ak.sum(pz, 1) ** 2, 0))
    mu_pt = ak.firsts(pt[ak.values_astype(a["lep_isMuon"], bool)])
    return {"pair_mass": ak.to_numpy(a["mass1"]), "trilep_mass": ak.to_numpy(m3), "nonZLep_pt": ak.to_numpy(mu_pt),
            "jets_size": ak.to_numpy(a["nJets"]), "bjets_size": ak.to_numpy(a["nBJets"])}


class Reader:
    """(observables, weights) per file and RNTuple, cached."""

    def __init__(self, indir):
        self.indir, self.cache = indir, {}

    def files(self, sample):
        if sample == "MuonEG":
            return sorted(glob.glob(str(self.indir / "Skim_TriLep_MuonEG_*.root")))
        p = self.indir / f"Skim_TriLep_{sample}.root"
        return [str(p)] if p.exists() else []

    def get(self, f, name, wfield):
        key = (f, name)
        if key not in self.cache:
            with uproot.open(f) as fh:
                if name not in [k.split(";")[0] for k in fh.keys(recursive=False)]:
                    self.cache[key] = None
                else:
                    t = fh[name]
                    ws = [k for k in t.keys() if k.startswith("weight")]
                    a = t.arrays(FIELDS + ws)
                    self.cache[key] = (observables(a), {k: ak.to_numpy(a[k]).astype(np.float64) for k in ws})
        v = self.cache[key]
        if v is None:
            return None
        if wfield not in v[1]:
            raise KeyError(f"{f}:{name} has no field {wfield}")
        return v[0], v[1][wfield]

    def hist(self, samples, obs, edges, lane="Central", wfield="weight"):
        """Histogram (numpy sumw, sumw2) of samples in SB_2E1MU_<lane> with weight field wfield."""
        sw = np.zeros(len(edges) - 1)
        s2 = np.zeros(len(edges) - 1)
        for s in samples:
            for f in self.files(s):
                r = self.get(f, f"SB_2E1MU_{lane}", wfield)
                if r is None:
                    continue
                x = np.clip(r[0][obs], edges[0], edges[-1] - 1e-6)  # flow into the edge bins
                sw += np.histogram(x, edges, weights=r[1])[0]
                s2 += np.histogram(x, edges, weights=r[1] ** 2)[0]
        return sw, s2

    def has_lane(self, sample, lane):
        fs = self.files(sample)
        return bool(fs) and self.get(fs[0], f"SB_2E1MU_{lane}", "weight") is not None


def merged_edges(tot_fn, edges):
    e = list(edges)
    while True:
        small = [i for i, v in enumerate(tot_fn(e)) if v < MIN_EXP]
        if not small or len(e) <= 2:
            return e
        i = small[-1] + 1
        del e[i if i < len(e) - 1 else i - 1]


def th1(name, sw, s2, edges):
    h = ROOT.TH1D(name, "", len(edges) - 1, np.array(edges, dtype=float))
    h.SetDirectory(0)
    for i, (v, e2) in enumerate(zip(sw, s2), 1):
        if v <= 0:  # combine needs positive bins
            v, e2 = 1e-4, max(e2, 1e-8)
        h.SetBinContent(i, v)
        h.SetBinError(i, np.sqrt(e2))
    return h


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tag", default="Run2E1Mu_SRTree_RunSyst_HcToWABTagEff")
    ap.add_argument("--sf", default="eemu", choices=["eemu", "emm", "mmm"])
    a = ap.parse_args()
    rd = Reader(REPO / "SKNanoOutput" / "TriLepton" / a.tag / "2024")
    eemu = json.load(open(m.RES / "eemu.json"))["ZG"]["nominal"]
    inst = json.load(open(m.RES / "convsf.json"))
    sf, sfu = {"eemu": (eemu["sf"], eemu["total"]), "emm": (inst["1E2MU"]["nominal"]["sf"], inst["1E2MU"]["nominal"]["total"]),
               "mmm": (inst["3MU"]["nominal"]["sf"], inst["3MU"]["nominal"]["total"])}[a.sf]
    syst = {k: v for k, v in json.load(open(SYST))["SR1E2Mu"].items()
            if v.get("group") != ["signal"] and "conversion_SR1E2Mu" not in k}
    shapes = {k: v["variations"] for k, v in syst.items() if v["type"] == "shape"}
    lnn = {k: v for k, v in syst.items() if v["type"] == "lnN"}

    def nominal(p, obs, edges):
        if p == "nonprompt":
            return rd.hist(["MuonEG"], obs, edges, "Nonprompt")
        sw, s2 = rd.hist(PROCS[p], obs, edges)
        k = sf if p == "conversion" else 1.
        return sw * k, s2 * k * k

    def variation(p, obs, edges, v):
        """Histogram of process p with variation name v (lane if the RNTuple exists, else a weight field)."""
        k = sf if p == "conversion" else 1.
        if p == "nonprompt":
            sw, s2 = rd.hist(["MuonEG"], obs, edges, "Nonprompt", f"weight_{v}")
        elif any(rd.has_lane(s, v) for s in PROCS[p]):
            sw, s2 = rd.hist(PROCS[p], obs, edges, v)
        else:
            sw, s2 = rd.hist(PROCS[p], obs, edges, "Central", f"weight_{v}")
        return sw * k, s2 * k * k

    summary = {}
    for obs, (edges0, xt) in OBS.items():
        tot = lambda e: sum(nominal(p, obs, e)[0] for p in PROCS)
        e = merged_edges(tot, edges0)
        od = OUT / obs
        od.mkdir(parents=True, exist_ok=True)
        f = ROOT.TFile.Open(str(od / "shapes.root"), "RECREATE")
        d = f.mkdir(CH)
        d.cd()
        rates = {}
        sw, s2 = rd.hist(["MuonEG"], obs, e)
        th1("data_obs", sw, s2, e).Write("data_obs")
        rates["data_obs"] = float(sw.sum())
        nom = {p: nominal(p, obs, e) for p in PROCS}
        dummy = (nom["ttZ"][0] * 1e-6, nom["ttZ"][1] * 1e-12)
        for p, (sw_, s2_) in list(nom.items()) + [("dummy", dummy)]:
            th1(p, sw_, s2_, e).Write(p)
            rates[p] = float(sw_.sum())
        used = {}
        for n, (vu, vd) in shapes.items():
            procs = [p for p in syst[n]["group"] if p in PROCS]
            for p in procs:
                for v, lab in ((vu, "Up"), (vd, "Down")):
                    sw_, s2_ = variation(p, obs, e, v)
                    th1(f"{p}_{n}{lab}", sw_, s2_, e).Write(f"{p}_{n}{lab}")
            used[n] = procs
        f.Close()
        procs = ["dummy"] + list(PROCS)
        W = 26
        L = [f"# SB_eemu datacard (SignalRegion/python/sbEEMu.py), input {a.tag}, observable {obs} ({xt}), bins {e}",
             f"# conversion x {sf:.3f} ({a.sf} SF); process 0 = dummy (1e-6 x ttZ), r = 0 frozen: background-only model",
             "imax 1", "jmax *", "kmax *", "-" * 40,
             "shapes * * shapes.root $CHANNEL/$PROCESS $CHANNEL/$PROCESS_$SYSTEMATIC", "-" * 40,
             f"bin {CH}", f"observation {rates['data_obs']:.1f}", "-" * 40,
             "bin".ljust(61) + "".join(CH.ljust(W) for _ in procs),
             "process".ljust(61) + "".join(p.ljust(W) for p in procs),
             "process".ljust(61) + "".join(str(i).ljust(W) for i in range(len(procs))),
             "rate".ljust(61) + "".join("-1".ljust(W) for _ in procs), "-" * 40]
        row = lambda n, t, vals: n.ljust(52) + " " + t.ljust(8) + "".join(str(vals.get(p, "-")).ljust(W) for p in procs)
        for n, v in lnn.items():
            L.append(row(n, "lnN", {p: f"{v['value']}" for p in v["group"] if p in PROCS}))
        L.append(row("CMS_B2G25013_Norm_conversion_SBeemu_2024", "lnN", {"conversion": f"{1 + sfu / sf:.3f}"}))
        for n, ps in used.items():
            L.append(row(n, "shape", {p: "1" for p in ps}))
        L.append(f"{CH} autoMCStats 5")
        (od / "datacard.txt").write_text("\n".join(L) + "\n")
        bk = list(PROCS)
        summary[obs] = {"edges": e, "rates": rates, "data_over_pred": rates["data_obs"] / sum(rates[p] for p in bk)}
        json.dump(summary[obs], open(od / "yields.json", "w"), indent=1)
        print(f"{obs:12s} bins {len(e) - 1:2d} {e}  data {rates['data_obs']:.0f}  pred {sum(rates[p] for p in bk):.1f}")
    json.dump({"tag": a.tag, "sf": [a.sf, sf, sfu], "observables": summary}, open(OUT / "summary.json", "w"), indent=1)


if __name__ == "__main__":
    main()
