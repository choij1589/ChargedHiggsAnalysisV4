"""Training history and performance summary of the 2024 ParticleNet (docs/PLAN_ParticleNet.md step 3, P8).

  python ParticleNet/python/plotTraining.py [--model-dir DIR] [--style an|pw]

Input: <model-dir>/<band>/net<j>/{history.json, metrics.json} (train.py), bands belowZ, onZ, aboveZ, folds j = 0..4.
Plots (ParticleNet/plots/<AN|PW>/2024/training/): loss_<band> (total loss of the training and early-stopping folds per
fold network vs epoch), auc_<band> (signal vs background AUC on the early-stopping fold vs epoch).
Table: ParticleNet/results/2024/training.{txt,json}: per band and fold the epochs, best early-stopping loss, AUC on the
train / early-stopping / test folds, and per mass point the test-fold window AUCs (signal vs all background and vs each
class), the maximal distance correlations on the early-stopping fold and the minimal train-vs-test KS p-value.
Environment NanoV15.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import ROOT

REPO = Path(__file__).resolve().parents[2]
import sys  # noqa: E402
sys.path.insert(0, str(REPO / "Common" / "Tools"))
import plotter  # noqa: E402

ROOT.gROOT.SetBatch(True)
ROOT.gErrorIgnoreLevel = ROOT.kWarning
BANDS = {"belowZ": "15 #leq m_{A} < 80 GeV", "onZ": "80 #leq m_{A} < 100 GeV", "aboveZ": "100 #leq m_{A} #leq 125 GeV"}
NFOLD = 5


def graph(xs, ys):
    g = ROOT.TGraph(len(xs))
    for i, (x, y) in enumerate(zip(xs, ys)):
        g.SetPoint(i, float(x), float(y))
    return g


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model-dir", default="/mnt/SKNanoOutput_Run3/ParticleNet/2024/models/v2")
    ap.add_argument("--style", default="an", choices=list(plotter.STYLES))
    a = ap.parse_args()
    md = Path(a.model_dir)
    outd = plotter.plot_dir("ParticleNet", a.style, "2024") / "training"
    fmt = plotter.STYLES[a.style]["format"]
    summary, lines = {}, [f"ParticleNet training summary ({md}; ParticleNet/python/plotTraining.py)"]
    for band, blabel in BANDS.items():
        hists = [json.load(open(md / band / f"net{j}" / "history.json")) for j in range(NFOLD)]
        mets = [json.load(open(md / band / f"net{j}" / "metrics.json")) for j in range(NFOLD)]
        for key, ytitle, yr in (("loss", "Loss", None), ("auc", "AUC (early-stopping fold)", None)):
            items, vals = [], []
            for j, h in enumerate(hists):
                ep = [e["epoch"] + 1 for e in h]
                col = plotter.PALETTE_LONG[j]
                if key == "loss":
                    tr, es = [e["train"]["loss"] for e in h], [e["es"]["loss"] for e in h]
                    vals += tr + es
                    items.append({"obj": graph(ep, tr), "kind": "line", "color": col, "style": ROOT.kDashed, "width": 2,
                                  "label": None})
                    items.append({"obj": graph(ep, es), "kind": "line", "color": col, "width": 2,
                                  "label": f"Network {j}"})
                else:
                    au = [e["es"]["auc"] for e in h]
                    vals += au
                    items.append({"obj": graph(ep, au), "kind": "line", "color": col, "width": 2,
                                  "label": f"Network {j}"})
            lo, hi = min(vals), max(vals)
            pad = 0.1 * (hi - lo)
            cfg = {"xTitle": "Epoch", "yTitle": ytitle, "xRange": (0, len(hists[0]) + 1),
                   "yRange": (lo - pad, hi + 5 * pad), "logy": False, "caption": [blabel], "captionPos": (0.19, 0.765), "show_lumi": False,
                   "legend": (0.62, 0.62, 0.93, 0.88),
                   "text": ["dashed: training fold, solid: early-stopping fold"] if key == "loss" else [],
                   "textPos": (0.19, 0.20)}
            c = plotter.GraphCanvas(items, cfg, style=a.style, has_data=False).draw()
            c.save(outd / f"{key}_{band}.{fmt}")
        # table
        b = {"folds": []}
        lines.append(f"\n{band}: {'net':>3s} {'epochs':>6s} {'best_es':>8s} {'AUC train':>9s} {'es':>6s} {'test':>6s}")
        for j, m in enumerate(mets):
            b["folds"].append({"net": j, "epochs": m["epochs"], "best_es_loss": m["best_es_loss"], **m["auc_table"]})
            t = m["auc_table"]
            lines.append(f"{'':8s}{j:3d} {m['epochs']:6d} {m['best_es_loss']:8.4f} {t['train']:9.3f} {t['es']:6.3f} {t['test']:6.3f}")
        pts = list(mets[0]["auc_window"]["test"])
        b["points"] = {}
        lines.append(f"{'':8s}{'point':13s} {'AUC all':>9s} {'nonprompt':>9s} {'diboson':>9s} {'ttX':>9s} {'dCor max':>11s} {'KS p min':>8s}")
        for mp in pts:
            aw = [m["auc_window"]["test"][mp] for m in mets]
            rng = {k: (min(x[k] for x in aw), max(x[k] for x in aw)) for k in aw[0]}
            dc = [m["dcor_es"][mp] for m in mets]
            dmax = (max(x["delta1"] for x in dc), max(x.get("delta2_3mu", 0.) for x in dc))
            ksp = min(v["p"] for m in mets for v in m["ks_train_vs_test"][mp].values())
            b["points"][mp] = {"auc_test_range": rng, "dcor_max": dmax, "ks_p_min": ksp}
            lines.append(f"{'':8s}{mp:13s} " + " ".join(f"{rng[k][0]:.2f}-{rng[k][1]:.2f}" for k in
                                                       ("all_bkg", "nonprompt", "diboson", "ttX"))
                         + f" {dmax[0]:.3f}/{dmax[1]:.3f} {ksp:8.3f}")
        summary[band] = b
    txt = "\n".join(lines)
    print(txt)
    rd = REPO / "ParticleNet" / "results" / "2024"
    rd.mkdir(parents=True, exist_ok=True)
    (rd / "training.txt").write_text(txt + "\n")
    (rd / "training.json").write_text(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
