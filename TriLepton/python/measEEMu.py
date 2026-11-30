"""e e mu regions of the 2024 TriLepton production (user 2026-11-29 / 30): conversion SF in the e e mu Z gamma region
(2E1MU/ZG) and the sideband SB_eemu (2E1MU/SB). Not an analyzer: reads the C++ TriLepton outputs.

  python TriLepton/python/measEEMu.py [--style an|pw] [--no-plots]

Input: SKNanoOutput/TriLepton/Run2E1Mu_HcToWABTagEff/2024/ (SKNano be6e21f, flags Run2E1Mu; data MuonEG C-I).
ZG: the SF of TriLepton/python/measConvSF.py (same components, uncertainties, conversion sets nominal DY 2J + TTG and
cross-check DYG) for channel 2E1MU: SF = (N_data - nonprompt(data) - prompt MC) / N_conv in m(3l).
Truth: which lepton is the conversion in the conversion MC of each region (electron types from
truth/electron_type_vs_genPartFlav, muons = all leptons (truth/lepton_type) minus electrons; conversion types 4, 5, -5, -6
of GenLeptonType), and the event-category composition (0 prompt, 1 conversion, 3 fake) of the prompt MC.
SB_eemu (region SB, formerly the ttZ CR): yields per component with the conversion scaled by each candidate SF (1, e mu mu 0.758, mu mu mu 0.946, the e e mu
ZG value), data / prediction; the data are not blinded here (validation region, user 2026-11-28).
Output: TriLepton/results/2024/eemu.{txt,json}; plots TriLepton/plots/<style>/2024/EEMu/ (ZG before / after its SF, SB_eemu
with the e e mu SF). The installed ConvSF (convsf_HcToWA.json, e mu mu / mu mu mu) is not touched.
"""
import argparse
import json
import sys
from pathlib import Path

import ROOT

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import measConvSF as m  # noqa: E402

ROOT.gROOT.SetBatch(True)
TAG = "Run2E1Mu_SRTree_RunSyst_HcToWABTagEff"  # SKNano 1114328 (region SB); the first e e mu production (Run2E1Mu_HcToWABTagEff) has region TTZ
CH = "2E1MU"
CONV_TYPES = (4, 5, -5, -6)
INSTALLED = json.load(open(m.RES / "convsf.json"))
SF_EMM, SF_MMM = INSTALLED["1E2MU"]["nominal"]["sf"], INSTALLED["3MU"]["nominal"]["sf"]


def conv_flavour(st, samples, reg):
    """Weighted counts of converted electrons and muons in the conversion MC of region reg."""
    lt = st.hist(samples, f"{CH}/{reg}/truth/lepton_type")
    et = st.hist(samples, f"{CH}/{reg}/truth/electron_type_vs_genPartFlav")
    if lt is None or et is None:
        return {"electron": 0., "muon": 0.}
    ex = et.ProjectionX(f"px_{reg}_{abs(hash(tuple(samples)))}", 0, -1)
    n_all = sum(lt.GetBinContent(lt.FindBin(t)) for t in CONV_TYPES)
    n_el = sum(ex.GetBinContent(ex.FindBin(t)) for t in CONV_TYPES)
    return {"electron": n_el, "muon": n_all - n_el}


def categories(st, samples, reg):
    h = st.hist(samples, f"{CH}/{reg}/truth/event_category")
    names = ["prompt", "conversion", "conv+fake", "fake", "error"]
    return {n: (h.GetBinContent(i + 1) if h else 0.) for i, n in enumerate(names)}


def ttz_yields(st):
    p = lambda lane: f"{CH}/SB/{lane}/{m.YVAR}"
    y = {"data": st.yld(m.DATA[CH], p("Central"))[0], "nonprompt": st.yld(m.DATA[CH], p("Nonprompt"))[0],
         "nonprompt_up": st.yld(m.DATA[CH], p("Nonprompt_Up"))[0], "nonprompt_down": st.yld(m.DATA[CH], p("Nonprompt_Down"))[0],
         "conv": st.yld(m.DY2J + m.TTG, p("Central"))[0]}
    for s in m.PROMPT:
        y[s] = st.yld([s], p("Central"))[0]
    y["WZ"], y["ZZ"] = y["WZto3LNu"], y["ZZto4L"]
    for cat in ("ttX", "others"):
        y[cat] = sum(y[s] for s, (c, _) in m.PROMPT.items() if c == cat)
    y["ttZ"] = y["ttZtoLL_MLL50toInf"] + y["ttZtoLL_MLL4to50"]
    y["tZq"] = y["tZq"]
    return y


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--style", default="an", choices=list(m.plotter.STYLES))
    ap.add_argument("--no-plots", action="store_true")
    a = ap.parse_args()
    m.IN = m.REPO / "SKNanoOutput" / "TriLepton" / TAG / m.ERA
    m.DATA[CH] = ["MuonEG"]
    m.CHLAB[CH] = "ee#mu"
    m.REGLAB["SB"] = "SB"
    st = m.Store()
    res = {"ZG": {cs_: m.measure(st, CH, cs_) for cs_ in ("nominal", "DYG")}}
    sf = res["ZG"]["nominal"]["sf"]
    conv = m.DY2J + m.TTG
    prompt = list(m.PROMPT)
    res["truth"] = {reg: {"conversion_MC_converted_lepton": conv_flavour(st, conv, reg),
                          "conversion_MC_categories": categories(st, conv, reg),
                          "prompt_MC_categories": categories(st, prompt, reg),
                          "prompt_MC_converted_lepton": conv_flavour(st, prompt, reg)} for reg in ("ZG", "SB")}
    y = ttz_yields(st)
    other = y["nonprompt"] + sum(y[s] for s in m.PROMPT)
    res["SB"] = {"yields": y, "prediction": {}}
    for name, k in (("no SF", 1.), ("e mu mu SF", SF_EMM), ("mu mu mu SF", SF_MMM), ("e e mu ZG SF", sf)):
        pred = other + k * y["conv"]
        res["SB"]["prediction"][name] = {"sf": k, "conv": k * y["conv"], "total": pred, "data_over_pred": y["data"] / pred}

    r = res["ZG"]
    L = ["e e mu regions, 2024 (TriLepton/python/measEEMu.py), production " + TAG, ""]
    for cs_ in ("nominal", "DYG"):
        q = r[cs_]
        yy = q["yields"]
        L.append(f"ZG conversion SF [{cs_}]: {q['sf']:.3f} +- {q['total']:.3f} ({100 * q['total'] / q['sf']:.1f}%): stat {q['stat']:.3f}, "
                 f"nonprompt {q['nonprompt']:.3f}, theory {q['theory']:.3f}")
        L.append(f"    yields: data {yy['data']:.1f}, nonprompt {yy['nonprompt']:.2f}, conv {yy['conv']:.2f} +- {yy['conv_stat']:.2f}, "
                 f"WZ {yy['WZ']:.2f}, ZZ {yy['ZZ']:.2f}, ttX {yy['ttX']:.2f}, others {yy['others']:.2f}")
    L.append(f"    installed: e mu mu {SF_EMM:.3f}, mu mu mu {SF_MMM:.3f}")
    for reg, t in res["truth"].items():
        c = t["conversion_MC_converted_lepton"]
        tot = c["electron"] + c["muon"]
        L.append(f"truth {reg}: converted lepton in the conversion MC: electron {c['electron']:.2f} ({100 * c['electron'] / tot if tot else 0:.0f}%), "
                 f"muon {c['muon']:.2f}; conversion MC categories " + ", ".join(f"{k} {v:.2f}" for k, v in t["conversion_MC_categories"].items()))
        L.append(f"    prompt MC categories " + ", ".join(f"{k} {v:.2f}" for k, v in t["prompt_MC_categories"].items())
                 + f"; converted lepton in the prompt MC: e {t['prompt_MC_converted_lepton']['electron']:.2f}, mu {t['prompt_MC_converted_lepton']['muon']:.2f}")
    L.append(f"SB_eemu yields: data {y['data']:.0f}, nonprompt {y['nonprompt']:.2f} (up {y['nonprompt_up']:.2f}, down {y['nonprompt_down']:.2f}), "
             f"conv (no SF) {y['conv']:.2f}, ttZ {y['ttZ']:.2f}, tZq {y['tZq']:.2f}, ttX total {y['ttX']:.2f}, WZ {y['WZ']:.2f}, ZZ {y['ZZ']:.2f}, others {y['others']:.2f}")
    for name, p in res["SB"]["prediction"].items():
        L.append(f"    {name:13s} (x{p['sf']:.3f}): conv {p['conv']:.2f}, prediction {p['total']:.2f}, data / prediction {p['data_over_pred']:.3f}")
    txt = "\n".join(L)
    print(txt)
    (m.RES / "eemu.txt").write_text(txt + "\n")
    (m.RES / "eemu.json").write_text(json.dumps(res, indent=1))
    if a.no_plots:
        return
    od = m.REPO / "TriLepton" / "plots" / m.plotter.STYLES[a.style]["dir"] / m.ERA / "EEMu"
    od.mkdir(parents=True, exist_ok=True)
    vars_ = ["trilep_mass", "pair_mass", "ZCand_mass", "muons_1_pt", "muons_1_eta", "electrons_1_pt", "electrons_1_scEta",
             "electrons_2_pt", "electrons_2_scEta", "jets_size", "bjets_size", "METv_pt", "nonZLep_pt", "jets_1_pt"]
    m.XT.update({"pair_mass": "m(e^{+}e^{-}) [GeV]", "electrons_2_pt": "p_{T}(e_{2}) [GeV]", "electrons_2_scEta": "#eta_{SC}(e_{2})",
                 "electrons_1_pt": "p_{T}(e_{1}) [GeV]", "electrons_1_scEta": "#eta_{SC}(e_{1})", "muons_1_pt": "p_{T}(#mu) [GeV]",
                 "muons_1_eta": "#eta(#mu)"})
    for var in vars_:
        m.plot(st, CH, "ZG", var, 1., a.style, od, "preSF")
        m.plot(st, CH, "ZG", var, sf, a.style, od, "postSF")
        m.plot(st, CH, "SB", var, sf, a.style, od, "postSF")


if __name__ == "__main__":
    main()
