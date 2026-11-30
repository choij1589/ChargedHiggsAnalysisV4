"""Validation plots of the diboson b-jet promotion (python/promotion.py; AN-25-154 fig:DataAugment).

  python ParticleNet/python/plotPromotion.py --input-dir DIR [--style an|pw]

Per sample (WZto3LNu, ZZto4L) and channel: genuine b-tagged events vs the promoted zero-b events, raw, with the nJets
weight, and with nJets + (pT, |eta|) weights, unit-normalized, ratio to genuine. Variables: nJets, nBJets, leading b-jet
pT and |eta|, leading-jet pT, A-candidate mass (mass1), leading-lepton pT, MET. The promotion is recomputed exactly as
in build_dataset.py (deterministic). Outputs: ParticleNet/plots/<AN|PW>/2024/promotion/<sample>_<CH>/<var>.<png|pdf>
and promotion_summary.json (n_b fractions, weight ranges).
NanoV15 environment (ROOT, uproot, awkward).
"""
import argparse
import json
import os
import sys

import awkward as ak
import numpy as np
import ROOT

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "Common", "Tools"))
import pnet_io  # noqa: E402
import promotion  # noqa: E402
import plotter  # noqa: E402

ROOT.gROOT.SetBatch(True)
ROOT.gErrorIgnoreLevel = ROOT.kWarning
SAMPLES = ["WZto3LNu", "ZZto4L"]
FIELDS = pnet_io.OBJ_FIELDS + pnet_io.EVT_FIELDS + ["allTight", "passSR", "weight_genpu"]
CH_LABEL = {"1E2MU": "e#mu#mu", "3MU": "#mu#mu#mu"}
VARS = {  # name: (x title, bins, lo, hi)
    "nJets": ("N_{jets}", 8, 1.5, 9.5),
    "nBJets": ("N_{b jets}", 3, 0.5, 3.5),
    "bjet1_pt": ("Leading b jet p_{T} [GeV]", 24, 20, 260),
    "bjet1_abseta": ("Leading b jet |#eta|", 10, 0, 2.5),
    "jet1_pt": ("Leading jet p_{T} [GeV]", 24, 20, 380),
    "mass1": ("m_{#mu#mu} [GeV]", 30, 10, 160),
    "lep1_pt": ("Leading lepton p_{T} [GeV]", 24, 10, 250),
    "MET": ("p_{T}^{miss} [GeV]", 20, 0, 200),
}


def columns(arr, isb):
    isb = ak.values_astype(isb, bool)
    bpt, beta = arr["jet_pt"][isb], arr["jet_eta"][isb]
    return {"nJets": ak.to_numpy(ak.num(arr["jet_pt"])), "nBJets": ak.to_numpy(ak.sum(isb, axis=1)),
            "bjet1_pt": ak.to_numpy(ak.fill_none(ak.firsts(bpt), -1)),
            "bjet1_abseta": np.abs(ak.to_numpy(ak.fill_none(ak.firsts(beta), -9))),
            "jet1_pt": ak.to_numpy(ak.fill_none(ak.firsts(arr["jet_pt"]), -1)),
            "mass1": ak.to_numpy(arr["mass1"]), "lep1_pt": ak.to_numpy(ak.max(arr["lep_pt"], axis=1)),
            "MET": ak.to_numpy(arr["MET_pt"])}


def hist(name, v, w, spec):
    _, n, lo, hi = spec
    h = ROOT.TH1D(name, "", n, lo, hi)
    h.SetDirectory(0)
    h.Sumw2()
    x = np.clip(v, lo + 1e-6, hi - 1e-6)  # under / overflow into the edge bins
    for xi, wi in zip(x, w):
        h.Fill(float(xi), float(wi))
    return h


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input-dir", required=True)
    ap.add_argument("--style", default="an", choices=list(plotter.STYLES))
    a = ap.parse_args()
    out = plotter.plot_dir("ParticleNet", a.style, "2024") / "promotion"
    summary = {}
    for s in SAMPLES:
        f = os.path.join(a.input_dir, f"Skim_TriLep_{s}.root")
        for ch in ("1E2MU", "3MU"):
            arr = pnet_io.read_ntuple(f, f"Train_{ch}", FIELDS)
            w = ak.to_numpy(arr["weight_genpu"]).astype(np.float64)
            mg = ak.to_numpy(arr["passSR"]).astype(bool)
            mz = ak.to_numpy(arr["allTight"]).astype(bool) & (ak.to_numpy(arr["nBJets"]) == 0)
            gen = {"arr": arr[mg], "w": w[mg], "entry": np.nonzero(mg)[0]}
            zero = {"arr": arr[mz], "w": w[mz], "entry": np.nonzero(mz)[0]}
            t = promotion.measure(gen)
            isb_p, nb_p = promotion.promote(zero, t, s, pnet_io.CHANNEL_ID[ch])
            w_nj, w_pe, cal = promotion.calibrate(gen, zero, isb_p)
            cg, cp = columns(gen["arr"], gen["arr"]["jet_isBtagged"]), columns(zero["arr"], isb_p)
            sets = [("Genuine b-tagged", cg, gen["w"], "#000000", "data"),
                    ("Promoted, raw", cp, zero["w"], plotter.PALETTE_LONG[1], "line"),
                    ("Promoted, N_{jets} weight", cp, zero["w"] * w_nj, plotter.PALETTE_LONG[0], "line"),
                    ("Promoted, + (p_{T}, |#eta|) weight", cp, zero["w"] * w_nj * w_pe, plotter.PALETTE_LONG[2], "line")]
            for var, spec in VARS.items():
                curves = [(lab, hist(f"{s}_{ch}_{var}_{i}", c[var], ww, spec), col, kind)
                          for i, (lab, c, ww, col, kind) in enumerate(sets)]
                cfg = {"xTitle": spec[0], "yTitle": "Fraction", "normalize": True, "rRange": [0.5, 1.5],
                       "rTitle": "Promoted / genuine", "legend": (0.50, 0.70, 0.93, 0.89),
                       "caption": [f"{s.split('to')[0]}, {CH_LABEL[ch]}"], "yHeadroom": 1.6}
                if var in ("bjet1_pt", "jet1_pt", "lep1_pt", "MET", "mass1"):
                    cfg.update({"logy": True, "yHeadroom": 30})
                plotter.ShapeCanvas(curves, cfg, style=a.style, era="2024", has_data=False).draw().save(
                    out / f"{s}_{ch}" / f"{var}.{plotter.STYLES[a.style]['format']}")
            wt = zero["w"] * w_nj * w_pe
            nb_g = cg["nBJets"]
            summary.setdefault(s, {})[ch] = {
                "n_genuine": int(len(gen["w"])), "n_zero_b": int(len(zero["w"])),
                "nb_frac_genuine": {"1": float(gen["w"][nb_g == 1].sum() / gen["w"].sum()),
                                    "2+": float(gen["w"][nb_g >= 2].sum() / gen["w"].sum())},
                "nb_frac_promoted": {"1": float(wt[nb_p == 1].sum() / wt.sum()), "2": float(wt[nb_p == 2].sum() / wt.sum())},
                "p1_by_njets_group": {str(k): round(v, 4) for k, v in t["p1"].items()},
                "w_nj": [round(x, 3) for x in cal["njets_weight"]],
                "w_pteta_range": [float(w_pe.min()), float(w_pe.max())]}
            print(s, ch, json.dumps(summary[s][ch]))
    out.mkdir(parents=True, exist_ok=True)
    json.dump(summary, open(out / "promotion_summary.json", "w"), indent=1)


if __name__ == "__main__":
    main()
