"""Results of the SB_eemu fit tests (SignalRegion/scripts/runSBeemu.sh): saturated GoF of data vs frequentist toys and
the background-only nuisance pulls, per observable.

  python SignalRegion/python/plotSBeemu.py [--style an|pw]

Input: SKNanoOutput/SignalRegionStudy/2024/SB_eemu/<obs>/ (higgsCombine.gof.{data,toys}.*, multidimfit.bonly.root).
p-value: fraction of toys with q >= q_data, and from a Gaussian with the toy mean and standard deviation (B2G recommendation: Gaussian approximation).
Pulls: (theta_hat - theta_0) / sigma_prefit = theta_hat for the normalized nuisances; constraint = post-fit sigma.
Outputs: SignalRegion/results/2024/sb_eemu.{txt,json}; plots SignalRegion/plots/<AN|PW>/2024/SB_eemu/gof_<obs>.
NanoV15 environment.
"""
import argparse
import glob
import json
import math
import sys
from pathlib import Path

import numpy as np
import ROOT
import uproot

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "Common" / "Tools"))
import plotter  # noqa: E402

ROOT.gROOT.SetBatch(True)
ROOT.gErrorIgnoreLevel = ROOT.kWarning
BASE = REPO / "SKNanoOutput" / "SignalRegionStudy" / "2024" / "SB_eemu"
XT = {"pair_mass": "m(e^{+}e^{-})", "trilep_mass": "m(ee#mu)", "nonZLep_pt": "p_{T}(#mu)", "jets_size": "N_{jets}",
      "bjets_size": "N_{b jets}"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--style", default="an", choices=list(plotter.STYLES))
    a = ap.parse_args()
    out = {}
    lines = ["SB_eemu fit tests (SignalRegion/python/plotSBeemu.py): saturated GoF, background-only fit", ""]
    for obs in XT:
        d = BASE / obs
        q0 = float(uproot.open(d / "higgsCombine.gof.data.GoodnessOfFit.mH120.root")["limit"]["limit"].array(library="np")[0])
        toys = np.concatenate([uproot.open(f)["limit"]["limit"].array(library="np")
                               for f in sorted(glob.glob(str(d / "higgsCombine.gof.toys.GoodnessOfFit.mH120.*.root")))])
        toys = toys[np.isfinite(toys)]
        p_emp = float((toys >= q0).mean())
        mu, sd = float(toys.mean()), float(toys.std())
        p_g = float(0.5 * math.erfc((q0 - mu) / (sd * math.sqrt(2))))
        nbins = len(json.load(open(d / "yields.json"))["edges"]) - 1
        # pulls
        f = ROOT.TFile.Open(str(d / "multidimfit.bonly.root"))
        fr = f.Get("fit_mdf")
        pulls = {}
        for i in range(fr.floatParsFinal().getSize()):
            v = fr.floatParsFinal().at(i)
            n = v.GetName()
            if n.startswith("prop_bin") or n == "r":
                continue
            pulls[n] = (v.getVal(), v.getError())
        f.Close()
        props = []
        f = ROOT.TFile.Open(str(d / "multidimfit.bonly.root"))
        fr = f.Get("fit_mdf")
        for i in range(fr.floatParsFinal().getSize()):
            v = fr.floatParsFinal().at(i)
            if v.GetName().startswith("prop_bin"):
                props.append((v.GetName(), v.getVal(), v.getError()))
        f.Close()
        out[obs] = {"q_data": q0, "n_toys": int(len(toys)), "toy_mean": mu, "toy_std": sd, "p_empirical": p_emp,
                    "p_gauss": p_g, "n_bins": nbins, "pulls": pulls,
                    "max_prop_pull": max((abs(p[1]) for p in props), default=0.)}
        big = sorted(pulls.items(), key=lambda kv: -abs(kv[1][0]))[:4]
        lines.append(f"{obs:12s} bins {nbins:2d}: q_data {q0:7.2f}, toys {mu:6.2f} +- {sd:5.2f} (n {len(toys)}), "
                     f"p = {p_emp:.3f} (Gaussian {p_g:.3f})")
        lines.append("    largest pulls: " + ", ".join(f"{n} {v:+.2f} +- {e:.2f}" for n, (v, e) in big)
                     + f"; max |MC-stat pull| {out[obs]['max_prop_pull']:.2f}")
        # GoF plot: toy distribution and the data value
        lo, hi = min(toys.min(), q0) * 0.8, max(toys.max(), q0) * 1.15
        h = ROOT.TH1D(f"toys_{obs}", "", 30, lo, hi)
        h.SetDirectory(0)
        for t in toys:
            h.Fill(float(t))
        cfg = {"xTitle": f"Saturated test statistic, {XT[obs]}", "yTitle": "Toys", "no_ratio": True, "yHeadroom": 1.6,
               "caption": ["SB_{ee#mu}", f"{nbins} bins"], "legend": (0.60, 0.80, 0.93, 0.88),
               "text": [f"Data: {q0:.1f}, p = {p_emp:.2f}"], "textPos": (0.60, 0.74)}
        c = plotter.ShapeCanvas([(f"Toys ({len(toys)})", h, plotter.PALETTE_LONG[0], "line")], cfg, style=a.style,
                                era="2024", has_data=True).draw()
        c.pad.cd()
        ymax = h.GetMaximum() * 1.0
        arr = ROOT.TArrow(q0, ymax * 0.6, q0, 0., 0.02, "|>")
        arr.SetLineColor(ROOT.kBlack)
        arr.SetFillColor(ROOT.kBlack)
        arr.SetLineWidth(2)
        arr.Draw()
        c._keep.append(arr)
        c.save(plotter.plot_dir("SignalRegion", a.style, "2024") / "SB_eemu" / f"gof_{obs}.{plotter.STYLES[a.style]['format']}")
    txt = "\n".join(lines)
    print(txt)
    res = REPO / "SignalRegion" / "results" / "2024"
    res.mkdir(parents=True, exist_ok=True)
    (res / "sb_eemu.txt").write_text(txt + "\n")
    (res / "sb_eemu.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
