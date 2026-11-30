# LOG: Trigger

Decisions and findings for the Trigger section of AN-26-267. Newest entry first.

## 2026-11-28 night (AN: trilepton thresholds, e e mu trigger of the ttZ CR, an-writer)

- **Written** (`Sections/Trigger.tex` `ssec:TriggerSel`, `ssec:TriggerSF`, uncertainty and closure paragraphs):
  - Trilepton offline thresholds (on the corrected lepton pT, not pT_corr): e mu mu (leading muon > 25 and e > 15) or e > 25 GeV, all muons > 10 GeV; mu mu mu 20 / 10 / 10 GeV; e e mu (ttZ CR, since 2026-11-30 SB eemu): mu > 25 GeV, or (e1 > 25 or e2 > 25) and mu > 10 GeV, both electrons > 15 GeV. The EMu paths and the MuonEG PD also select the e e mu events.
  - e e mu SF: same per-event enumeration over the muon and both electrons (Mu23 with Ele12 of either electron, or Mu8 with Ele23 of either electron); no new measurement.
  - SR signal yield changes: EMuTrigSF +0.5 / -1.7% (e mu mu), DblMuTrigSF +0.2 / -0.2% (mu mu mu) (`ssec:ExpSyst`). Trilepton closure stated as not yet made (TriLepton has no closure histograms).
- **Sources:** SKNano local clone, commit 6b1a017 (`HcToWABase.h:90-94` plateaus; `HcToWABase.cc:372-420` TrigEff, `:641-649` paths, `:663-688` BuildLeptonSel; `TriLepton.cc:73-85` PD per channel, `:532-544` triggers and plateaus, `:752-756` trigger SF set). e mu mu / mu mu mu thresholds identical at c657425 (`TriLepton.cc:510,514`), the code of the final TriLepton production. SR trigger variations: `LOG_SystUnc.md` 2026-11-28.
- **Mismatches:** none between the code and AN-25-154; the thresholds match `tab:TriLepRegions` (its e e mu wording "PT(mu) > 25 GeV, or PT > 25 GeV for the leading electron" is equivalent to the code).
- **Open:**
  - later phase (PLAN 2.4): MC closure of the trigger efficiencies with the trilepton selections (signal, WZ, e e mu); needs closure histograms in TriLepton.
  - later phase (PLAN 2.4): T1 comparison with the pT-picked formula of the previous analysis.
  - user decision (PLAN 2.4): C_data = C_MC stays an assumption; whether to study the pT and |eta| structure of the dimuon closure on the IsoMu24 subset.
  - user (PLAN 2.4): whether the pT-definition dependence of the Ele23 turn-on SF (22-26 GeV) needs action (entry 2026-11-27, Section 4 finalized).
  - later phase (PLAN 4): generator-level pT distributions of the signal.

## 2026-11-27 (AN: Section 4 and its appendix finalized)

- **Written** (an-writer) `Sections/Trigger.tex`, `Appendix/Trigger.tex`:
  - `fig:TrigSFEffect` from the TrigDZ plots (md5-identical copies in `Figures/DiLepton/2024/{DIMU,EMU}/`); band "legs and DZ filter". Numbers match `corrections.txt` (TrigDZ): MC/MC(Central) 1.051 / 1.017, data/MC 0.944 -> 0.992, 0.941 -> 0.957 (`corrections.txt` and `cutflow.md` are the sources; no `yields.txt`). The per-bin ratios (0.938, 0.964, 6.3-7.1%, ...) were computed on TrigSF; TrigDZ histograms are identical to TrigSF bin by bin (max relative difference 0).
  - Flagged dimuon-leg fits listed in the appendix (`tab:app-TrigDblMuFlagged`, `fig:app-TrigDblMuFits`). Sources: local `SKNanoOutput/TnP/2024/NUM_*Leg*/checkFitStatus.txt` (after the refits, 9 + 3 fits), `efficiency.root` per-member histograms, bin index = i_eta + 4 i_pT (tnp_tamsa `tnpConfig.py`). Flagged:
    - Mu17 data |eta| 1.2-2.1, 14-16 GeV: nominal, tag iso 0.1, 40 mass bins, fit range 75-115;
    - Mu17 data 0-0.9 / 25-30: fit range 65-105;
    - Mu17 data 2.1-2.4 / 40-50: tag iso 0.1, 40 mass bins;
    - Mu17 data 2.1-2.4 / 100-200: tag iso 0.1;
    - Mu17 sim 2.1-2.4 / 50-100: tag iso 0.3 (efficiency error 4.6 x the gen-matched truth error);
    - Mu8 data 2.1-2.4 / 10-15 and 0.9-1.2 / 20-25: 160 mass bins;
    - Mu8 data 2.1-2.4 / 25-30: tag iso 0.3.

    All data fits are flagged for the signal-yield error (3.1-7.4 x sqrt(S+B)). Largest shift from the nominal: 9.7e-4 (Mu17 100-200 GeV, stat 1.6e-3). Leaving the flagged variations out changes the total uncertainty by at most 1.6e-4 (sub-threshold bin, 0.00072 -> 0.00056). Still-flagged fits keep the production fit (`refit_flagged.py`); four plots copied from KNU `tnp_tamsa/results/HcToWA_MuonTrig_2024/*/plots/data/` to `Figures/Trigger/2024/fits/` (fitted and counted efficiencies agree within 4e-4).
  - Ele23 turn-on quantified from existing histograms (`SKNanoOutput/MeasTrigEff/.../ElLeg/os/ref/{cor,raw}/{num,den}_Ele23`, data Muon0/1 vs TTLL powheg; reproduces the corrected-pT SFs of `summary.txt`):
    - half-plateau point, data - TT: corrected pT +0.13 / +0.39 / +0.39 / +0.21 GeV; uncorrected pT +0.10 / +0.17 / -0.22 / -0.76 GeV (|eta_SC| bins 0-0.8, 0.8-1.4442, 1.566-2.0, 2.0-2.5);
    - the data scale correction moves the data turn-on by 0.03-0.95 GeV, most in the endcaps;
    - SF at 22-24 GeV: 0.70-0.87 corrected, 0.87-1.80 uncorrected; at 24-26 GeV: 0.92-1.03 corrected, 0.98-1.10 uncorrected.
  - Remaining AN TODOs tagged with their reason (later phase / not yet run / user decision).
- **Findings:**
  - Mu17 bin 6: only 4 of its 9 members are flagged (nominal, tag iso 0.1, 40 mass bins, fit range 75-115); the 2026-11-26 entry is corrected.
  - Ele23: the 22-24 GeV turn-on SF depends strongly on the pT definition; in the endcaps the uncorrected pT puts the data turn-on *before* the MC one, so the shift in corrected pT is not the scale correction alone. Neither pT is the online pT.
  - The 24-26 GeV Ele23 bin contains the offline e threshold (25 GeV) of the Mu8_Ele23 part of the EMU selection (`DiLepton.cc:500`): step-2 decision (1) ("offline pT cuts safely above the turn-ons") holds for Ele12 but not fully for Ele23 (SF differs by up to 0.13 between the pT definitions, |eta_SC| 2.0-2.5: 0.972 vs 1.100).
  - The e-mu leg plots still label DY as "alt. MC" (reference only; AN caption says so).
- **Open:** carried into the 2026-11-28 night entry.

## 2026-11-27 (AN: trigger-SF model without closure term; closure as a check)

- **Written** (an-writer) `Sections/Trigger.tex` (pairwise filters, uncertainties, MC closure), `Appendix/Trigger.tex`, `Sections/ObjectID.tex` caption:
  - DZ uncertainty = stat (+) spread of the binned SF (bins with N_den >= 1000 in max|eta| and leading pT): DblMu +0.18 / -0.14%, EMu +0.31 / -1.55% (`trigger_HcToWA.json#PairFilter`); DblMu up from max|eta| 0.9-1.2, down from lead pT 23-24 GeV; EMu up from max|eta| < 0.9, down from 2.4-2.5.
  - Uncertainties from the measurements only, no closure term (`HcToWABase::TrigSF`, `trigClosure_` = 0 since the JSON has no `TrigClosure`). Effect on the MC yield from the TrigDZ lanes (`closure.txt`): DIMU DY +0.24 / -0.20%, tt +0.27 / -0.24%; EMU tt +0.61 / -1.85%.
  - MC closure as a pass/fail check (criterion as in `trigClosure.py`): dimuon on the IsoMu24 subset with C = eps(path)/eps(path | IsoMu24), C_data = C_MC assumed; `tab:TrigClosureDiLep` (inclusive, IsoMu24, L1-seed ratios, C_MC, SF uncertainty; all pass); full-sample split (L1 condition removes 0.38% / 0.36% of the 0.73% / 0.90% gap); IsoMu24-subset binned observations (pT trend, |eta| structure 0.984-1.018) stated as observations; `fig:TrigClosureIsoMu24`; closure figures from TrigDZ.
- **Findings:**
  - The expected legs + DZ values (TrigSF lanes + JSON DZ) are DIMU +0.24/-0.21%, EMU +0.62/-1.86%; the AN quotes the TrigDZ lanes (above).
  - The DblMu -0.14% comes from the leading-pT 23-24 GeV bin (max|eta| 2.1-2.4 gives -0.13%; 2026-11-26 entry corrected).
  - Mu8Ele23 max|eta| 2.4-2.5 bin (N_den 1106) is -2.7% from its inclusive SF, beyond -1.55% (about 1.7 sigma, stat ~0.6%); not used (one value for both paths); stated in the AN.
  - IsoMu24-subset ratio "about 0.99 above 70 GeV" holds for the subleading pT (0.986-0.994), not the leading pT (0.996-1.005) (2026-11-27 TrigDZ entry corrected).
  - Observation: the step of the IsoMu24-subset closure in the subleading-muon pT lies between the 20-25 and 25-30 GeV bins, at the IsoMu24 threshold.
  - `HcToWABase.cc` still contains the closure-term mechanism (`trigClosure_`, hypot), dormant with the current JSON (md5 f6fbc637..., local = KNU).
- **Open:** TrigDZ DiLepton figures into the AN: Trigger done (entry above); ObjectID copies not covered by this log. Others carried into the 2026-11-28 night entry.

## 2026-11-27 (TrigDZ production: closure check passes)

- **Production** `TrigDZ` (DIMU and EMU, MC, 877 + 877 nodes, DAGs status 0, 2026-11-26 21:04), synced to `SKNanoOutput/DiLepton/Run{DiMu,EMu}_RunSyst_TrigDZ/2024/` (data files are links to the LepIDSF data). ZEE not rerun, stays on TrigSF.
- **Closure** (`Trigger/python/trigClosure.py`, default TrigDZ; `Trigger/results/2024/closure.txt`, plots `Trigger/plots/AN/2024/closure/`):

  | | inclusive | IsoMu24 fired (check) | L1 seed fired | C_MC | sigma (lanes) | result |
  |---|---|---|---|---|---|---|
  | DIMU DY | 0.9914 | **0.9987** | 0.9952 | 0.9927 | +0.0024 / -0.0020 | PASS (0.0013) |
  | DIMU tt | 0.9928 | **1.0018** | 0.9964 | 0.9910 | +0.0027 / -0.0024 | PASS (0.0018) |
  | EMU tt | **0.9968** | - | - | - | +0.0061 / -0.0185 | PASS (0.0032) |

  Statistical errors < 1e-4 (EMU DY, reference only: 0.9828 +- 0.0011). IsoMu24 fraction of the denominator 0.956 (DY), 0.967 (tt). The full production confirms the 4-file test (1.0005 / 1.0027).
- **Binned (IsoMu24 subset):** 1.02 at the lowest leading and subleading pT bins (20-25 and 10-20 GeV); above 70 GeV 0.986-0.994 in subleading pT, 0.996-1.005 in leading pT; |eta| structure within the leg bins (0.984-1.018). The check criterion applies to the integral only; noted for the AN.
- **DiLepton plots** (`DiLepton/python/plot.py`, DIMU and EMU TrigDZ, ZEE TrigSF, `--all-lanes`): `corrections.txt` identical to TrigSF (same nominal SF); only the trigger-SF band changes.

## 2026-11-26 (C_data = C_MC assumed)

- **Decided (user):** the event-level factor C = eps(path) / eps(path | IsoMu24) is assumed equal in data and MC, so it cancels in the SF (SF = eps_data / eps_MC from the legs; no code change). Basis: the T1 prediction closes in MC under the TnP tag condition (entry below); the inclusive non-closure is the event-level correlation, about 0.7-0.9% in MC. The dimuon closure check is made on the IsoMu24 subset; the inclusive closure and C_MC are reported. No extra uncertainty for C.
- **Production** `TrigDZ` (`hcto_prod/submit_trigdz.sh`, DIMU and EMU, MC only): trigger-SF lanes with the DZ uncertainty of the JSON, closure subsets; results in the 2026-11-27 entry.

## 2026-11-26 (dimuon closure: test of the tag-trigger conditioning)

- **Test** (`hcto_prod/l1test.sh`; 4 files each of DYto2Mu 2J MLL50 and TTLL powheg, DIMU). `DiLepton::FillTrigClosure` fills the DIMU closure also for events with HLT_IsoMu24 fired (`TrigClosure/IsoMu24/`, the TnP tag condition) and with a candidate L1 seed of the dimuon path fired (`TrigClosure/L1Seed/`: L1_SingleMu22, L1_SingleMu25, L1_DoubleMu_15_7, L1_DoubleMu0_Upt15_Upt7, L1_DoubleMu4p5er2p0_SQ_OS_Mass_Min7, _Mass_7to18, L1_DoubleMu4_SQ_OS_dR_Max1p2, L1_DoubleMu4p5_SQ_OS_dR_Max1p2), plus `pathNoL1`. L1 bits and HLT_IsoMu24 read through SKNano's `HLT_Path.json` (8 L1 entries added; local patch).
- **Result** (obs/exp, stat error):

  | | all | IsoMu24 fired | L1 seed fired |
  |---|---|---|---|
  | DY | 0.9945 +- 0.0016 | **1.0005 +- 0.0016** | 0.9974 +- 0.0016 |
  | tt | 0.9943 +- 0.0020 | **1.0027 +- 0.0019** | 0.9986 +- 0.0020 |

  The seed list is complete (path fires without a candidate seed in 5e-4 of the cases). The 4-file non-closure (0.55%) is smaller than in the full production (0.86% / 0.72%).
- **Finding:** the T1 prediction closes under the TnP tag condition (IsoMu24), so the leg efficiencies and the per-event formula are right for that condition. The inclusive non-closure is an event-level correlation of the dimuon path that the TnP legs do not see: about half from the L1 seed, the rest from the HLT level. In |eta| the IsoMu24 subset still shows the structure within the leg bins (0.975-1.021).
- **Checked:** the `data`/`sim` errors of the dimuon-leg `efficiency.root` include the fit systematics (e.g. Mu8 |eta| < 0.9, 10-15 GeV: 0.0007 vs nominal 0.0005; largest set shifts 1e-4 to 6e-4); small because the probe is a tight, isolated muon: 1-2e-4 on the plateau, 5-8e-4 at the turn-on and above 100 GeV. Hence the dimuon leg lanes move the MC yield by only +-0.06%.
- The treatment of C was decided the same day (entry above).

## 2026-11-26 (closure is a check; DZ uncertainty; dimuon closure fails)

- **Decided (user):** the MC closure is a check, not an uncertainty. The trigger-SF uncertainty comes from the measurements, including the DZ filters; the closure must pass within it. Supersedes the closure term of T3 (the `TrigClosure` correction was removed from the JSON; the loader treats it as absent = 0).
- **DZ uncertainty** (`makeTrigJson.py`): one inclusive number per trigger for all pT and eta; effDataUp/Down = effData x (1 +- sqrt(stat^2 + spread^2)), spread = largest positive / negative deviation of the binned SF (data/TT; max|eta| and leading-pT bins with N_den >= 1000) from the inclusive SF. DblMu_DZ: SF 0.99533 +0.18% -0.14% (+ from max|eta| 0.9-1.2; - from leading pT 23-24 GeV; corrected 2026-11-27); EMu_DZ (Mu23Ele12 bins): SF 0.99283 +0.31% -1.55% (the -1.55% from max|eta| 2.4-2.5, electron only, 1.4% of the e-mu DZ denominator; Mu8Ele23 see 2026-11-27). Previous JSON `hcto_prod/module_pre_trigsf/trigger_HcToWA.json.closureterm`.
- **Check on TrigSF + DZ** (`trigClosure.py --add-dz`): DIMU DY |obs/exp - 1| = 0.0086 vs sigma 0.0021, tt 0.0072 vs 0.0025: FAIL; EMU tt 0.0032 vs 0.0186: PASS (binned: 15-25 GeV down to 0.980). The dimuon failure was traced to the tag-trigger conditioning (L1-seed hypothesis tested and confirmed, entry above) and the check moved to the IsoMu24 subset (passes, 2026-11-27 TrigDZ).

## 2026-11-26 (AN: trigger SF results written; DiLepton figures and tables to the TrigSF production)

- **Written** (an-writer) `Sections/Trigger.tex` from "Dimuon legs" on (legs, pairwise filters, uncertainties, per-event SF, MC closure, validation), `Appendix/Trigger.tex`, and `Sections/ObjectID.tex` / `Appendix/ObjectID.tex` effect numbers and `tab:DiLeptonYields` from `Run*_RunSyst_TrigSF` (data/MC 0.992 / 0.957 / 0.983). The fit-nuisance part with the closure term is superseded by 2026-11-27 (no closure term).
- **Sources:** `Trigger/results/2024/{summary,closure}.txt`, `Trigger/data/2024/trigger_HcToWA.json` (md5 equal to KNU), `SKNanoOutput/TnP/2024/NUM_{Mu17Leg1,Mu8Leg2}_DEN_HcToWATight_2024/efficiency.root`, `DiLepton/plots/AN/2024/*/{corrections.txt,cutflow.md}`, `zpeak.txt`, KNU `HcToWABase.cc:293-390`, `DiLepton.cc:206-208,600-619,931-964`.
- **Findings:**
  - `corrections.txt` Central totals (first histogram, plot range) differ from `cutflow.md` by up to 0.15% (EMU MC 6.866e5 vs 6.876e5); the AN takes yields from the cutflow and ratios from corrections.txt (ratios agree).
  - Binned MC closure exceeds the inclusive one: DIMU max|eta| 0.973-1.012, EMU 0.980-0.990 between the offline thresholds and 25 GeV.
  - Data DZ efficiencies depend on max|eta| (dimuon SF 0.994-0.997, e-mu 0.977-0.996) and e-mu on pT; covered by the spread in the DZ uncertainty (entry above).
  - DIMU muon eta dips at |eta| ~ 0.25 remain with the trigger SF (0.938, 0.964 vs ~1.00), as expected from a leg SF uniform in |eta| < 0.9.
- **Open:** origin of the muon eta dips (PLAN 2.4); EMU 4% deficit and ttbar modelling (PLAN 2.2, 2.5). (Lane rerun: done as TrigDZ; flagged-fit list and Ele23 turn-on: done 2026-11-27; efficiency.root errors: checked 2026-11-26.)

## 2026-11-26 (step 3: TrigSF production, MC closure, closure term in the JSON)

- **Production** `DiLepton/Run{DiMu,EMu,ZEE}_RunSyst_TrigSF/2024` (MC only), all DAGs status 0; synced to `SKNanoOutput/DiLepton/*_TrigSF/2024/`; data files are links to the LepIDSF data files.
- **MC closure** (`Trigger/python/trigClosure.py`; lepton-level selection without the trigger requirement, observed path decision / expected from the MC legs, T1):
  - DIMU: DY 0.9914, tt 0.9928 (stat < 1e-4). Flat in both lepton pT within ~0.3% up to 150 GeV (0.98-0.99 above). In max|eta| the same pattern in DY and tt, 0.973-1.012 in 0.25-wide bins, alternating within the leg |eta| bins [0, 0.9, 1.2, 2.1, 2.4] (structure inside the coarse leg bins, averages out inclusively).
  - EMU: tt 0.9968; flat above 25 GeV, 0.980-0.988 at 15-25 GeV; max|eta| 0.974-1.017. DY -> tau tau 0.9828 +- 0.0011 (reference only, user decision (3)).
- **JSON:** the `TrigClosure` correction (DblMu 0.0086, EMu 0.0032) added here was removed the same day (superseded by "closure is a check", above).
- **DiLepton with trigger SFs** (`plot.py --all-lanes`, band includes `DblMuTrigSF` / `EMuTrigSF`, `config/plotting/systematics_DiLepton.json`): data/MC DIMU 0.944 -> **0.992**, EMU 0.941 -> **0.957**, ZEE 0.983 (no trigger SF measured for ee). MC / MC(Central): DIMU NoDblMuTrigSF 1.051, NoMuonIDSF 1.114 (ID x trigger), NoPileupReweight 1.010; EMU NoEMuTrigSF 1.017, NoElectronIDSF 1.081, NoElectronRecoSF 1.099, NoMuonIDSF 1.048, NoBtagSF 1.024, NoPU 1.015, TopPt applied 0.986 (data/MC 0.970); ZEE NoElectronIDSF 1.148 and NoElectronRecoSF 1.193 include the proxy trigger SF (chain).

## 2026-11-26 (step 3: per-event trigger SF implemented; lanes follow the SF chain)

- **JSON:** `Trigger/python/makeTrigJson.py` -> `Trigger/data/2024/trigger_HcToWA.json` (copied to `HcToWA_Analyzers/data/2024/Trigger/`): DblMu_Mu17Leg, DblMu_Mu8Leg (tnp_tamsa nominal fit, error = stat (+) syst), EMu_{Mu23,Mu8,Ele23,Ele12}Leg (statistical; ECAL-gap row = 0.8-1.4442 row), PairFilter {DblMu_DZ, EMu_DZ}; ValType effData/effMC with Up/Down; clamp flow.
- **Code** (`HcToWA_Analyzers`, previous version `hcto_prod/module_pre_trigsf/`): `HcToWABase::LoadTriggerEfficiencies`, `TrigEff` (T1: 3^N leg states, nesting per lepton, x pairwise filter), `TrigSF` (data/MC; var up = data up and MC down; the optional closure term is dormant since 2026-11-26). DiLepton: factors `kFDblMuTrig` (DIMU), `kFEMuTrig` (EMU), lanes `DblMuTrigSF_{Up,Down,NotImplemented}`, `EMuTrigSF_*`; MC closure histograms `<ch>/Central/TrigClosure/{incl,pt1,pt2,maxeta}_{den,obs,exp}` (lepton-level selection without the trigger requirement; EMU without jet cuts; weight MC x PU).
- **Decided (user):** a `<Factor>_NotImplemented` lane removes the factor and every SF measured on top of it (trigger legs are measured on tight-ID leptons, the electron ID SF on reconstructed electrons): NoElectronRecoSF also drops the electron ID and trigger SFs; NoElectronIDSF the e-mu trigger SF and the ZEE proxy trigger SF; NoMuonIDSF the dimuon and e-mu trigger SFs. Implemented as a factor mask per lane (`WeightLane::removed`).
- Plot band label: "Stat." when no systematic band is drawn (No<Factor>, _Applied sets), "Stat.+Syst." for Central (`plotter.StackCanvas`).
- One-file test (`hcto_prod/trigsf_test.sh`): per-event SF mean DIMU 0.952 (DY) / 0.946 (TT), EMU 0.984 (TT); superseded by the TrigSF production (entry above).

## 2026-11-26 (step 2 decisions: binning, uncertainties, pairwise filters)

- **Decided (user):** (1) e-mu leg binning as proposed (`Trigger/python/measEMuEff.py` BINS); no check of the turn-on bins in uncorrected pT, since the offline pT cuts are safely above the turn-ons (for Ele23 see 2026-11-27). (3) DY is not a meaningful alternative MC for the e-mu legs: reference only, not an uncertainty; the e-mu leg uncertainty is statistical (data Clopper-Pearson, MC weighted binomial). Supersedes the alt-MC part of T2 for the e-mu legs and pairwise filters. (4) Pairwise filters: one inclusive number each, for all pT and eta (supersedes the binned option of T6): dimuon DZ (= DZ_Mass3p8) data 0.99461, TT 0.99928, SF 0.9953; e-mu DZ data 0.98867, TT 0.99581, SF 0.9928 (Mu23Ele12; Mu8Ele23 0.98911 / 0.99622 / 0.9929, the same within 4e-4), one value for both e-mu paths.
- **(2) Same-sign check** (user asked whether requiring Qe + Qmu = 0 solves it): the nominal selection is already opposite sign; the check subtracts the same-sign yield as an estimate of the non-prompt contamination left in the OS sample (up to +2.2% for endcap electrons at 15-25 GeV). Opposite sign only, nothing assigned.

## 2026-11-26 (steps 1 and 2: results for review)

- **Productions:** MeasTrigEff data (Muon0/1, EGamma0/1, MuonEG) and MC (TTLL powheg, DY 2J), DAGs status 0, synced to `SKNanoOutput/MeasTrigEff/`; dimuon-leg fits (`run_trig_legs.sh`).
- **Step 1, dimuon legs:** fit check (`checkFitStatus.py`) flagged 52 (Mu17) / 36 (Mu8) fits; refits with likelihood offsetting (`hcto_prod/tnp_prod/refit_flagged.py`, `tnp_tamsa/config/HcToWA_fittest.py` imports `HcToWA_MuonTrig_2024`) accepted 43 / 33; 9 / 3 still flagged (list in 2026-11-27; Mu17 bin 6: ~700 passing probes, yield errors 3-7 x sqrt(S+B), background shape at its limit, sub-threshold). Results in `SKNanoOutput/TnP/2024/NUM_{Mu17Leg1,Mu8Leg2}_DEN_HcToWATight_2024/`; plots `LeptonID/plots/AN/2024/NUM_*Leg*/` (`plotSFMaps.py`, `plotEff1D.py`). Plateau SF: Mu8 0.948-0.999 (median 0.969), Mu17 median 0.988; barrel data ~0.945 vs MC ~0.98. Sub-threshold Mu17 cells (pT < 16 GeV): efficiencies ~0, SF undefined (2.4 +- 4); the per-event formula uses the efficiencies.
- **Step 2, e-mu legs and pairwise filters:** `Trigger/python/measEMuEff.py` -> `Trigger/results/2024/{emu_legs.root,summary.txt}`, plots `Trigger/plots/AN/2024/{legs,pair}/`. Binning (accepted 2026-11-26): electrons |eta_SC| [0, 0.8, 1.4442, 1.566, 2.0, 2.5], Ele12 pT [15, 17, 20, 25, 30, 40, 50, 100, 500], Ele23 [15, 20, 22, 24, 26, 28, 30, 35, 40, 50, 100, 500]; muons |eta| [0, 0.9, 1.2, 2.1, 2.4], Mu8 [10, 12, 15, 20, 30, 50, 100, 500], Mu23 [10, 15, 20, 22, ..., 500].
  - Mu8 / Mu23 plateau: data ~0.945 vs TT 0.973 in the barrel (SF ~0.97), as the Mu17 TnP leg; endcap SF 1.01-1.04.
  - Ele12: SF 0.92-0.97 at 15-20 GeV in the endcaps, ~1.0-1.05 in the barrel; Ele23 turn-on (22-26 GeV, corrected pT): data later than MC, SF 0.70-0.87 in 22-24 GeV (T4; quantified 2026-11-27).
  - Checks (efficiency shifts): T5 conditioning <= 3e-4 (negligible); bit 6 alone +1 to +2.9% (bit 0 matters); same-sign subtraction up to +2.2% (endcap electrons, 15-25 GeV; not assigned, step-2 decision (2)); reference-trigger bias for the muon legs -4% at 10-20 GeV, -1.3% at 20-30, < 0.2% above (the e-mu muon-leg filter runs only after the e-mu L1 seed, which a low-pT electron can miss without the Ele30 reference; for Mu8 it matters only with Ele23).
  - DY 2J alternative MC: statistically limited above 100 GeV (|DY - TT| up to 0.2); reference only (step-2 decision (3)).
  - Pairwise filters: dimuon DZ data 0.99461 vs TT 0.99928 (SF 0.9953); Mass3p8 adds nothing (DZ_Mass3p8 = DZ to 4e-7 in MC, m > 50 GeV); not flat in max|eta| (chi2 935/4: 0.9932-0.9967), flat in leading pT within ~5e-4. e-mu DZ SF 0.9928, eta dependent (data 0.9935 at |eta| < 0.9 to 0.965 at 2.4-2.5) and rising with pT. Inclusive values used (step-2 decision (4)).

## 2026-11-26 (no trigger matching in the fake-rate measurement either)

- **Decided (user):** the fake-rate measurement is not trigger matched (muons and electrons alike), so no selection in the analysis uses trigger-object matching. Reason: NanoAODv15 keeps a muon trigger object only if it passes a quality bit, and no bit covers the final filters of Mu8/Mu17_TrkIsoVVL (`LOG_BkgEst.md` 2026-11-25, 2026-11-26). The trigger-leg efficiencies (TnP) still match to their own filters.

## 2026-11-25 (no trigger matching in the analysis)

- **Decided (user, PLAN_BkgEst F9):** the analysis selections (SR, application region, control regions) do not require trigger-object matching. The per-event trigger SF (T1) is therefore applied to events whose path may have been fired by objects other than the selected leptons; the MC closure covers this. (Matching in the fake-rate measurement dropped 2026-11-26, entry above.)

## 2026-11-25 (T3 revised: one nuisance per SF)

- **Decided (user):** each ID and trigger SF enters the fit as a single source, since these systematics are small compared to the others. Trigger: one nuisance for the dimuon SF and one for the e-mu SF (all legs and pairwise filters varied coherently, data up / MC down). The closure term added in quadrature here is superseded by 2026-11-26 (closure is a check).

## 2026-11-25 (AN: Trigger section written)

- **Written** (an-writer) `Sections/Trigger.tex` (skeleton replaced): method part (paths, legs and pairwise filters, NanoAODv15 filter bits, `tab:TrigLegDef`, dimuon and e-mu leg setups, T1-T6); results filled 2026-11-26 / 2026-11-27.
- **Mismatches** (AN-25-154 vs 2024 code, written into the AN as method differences): e-mu electron leg = bit 6 AND bit 0 and conditioned on the muon leg (AN-25-154: bit 6, unconditioned); per-event efficiency = OR of the paths (AN-25-154 formula misses one mu mu mu case; its code picked legs by pT); pairwise efficiencies with uncertainty and from path decisions (AN-25-154 text: matched to filter objects; code: path decision, no uncertainty); muon-leg reference Ele30 (AN-25-154 text Ele32, code Ele30); no AltTag.
- **Open:** prescales of the reference paths (no local information; narrowed to "not obtainable" in `LOG_Dataset.md` 2026-11-28 night); generator-level signal pT plots (PLAN 4). Others resolved (e-mu DZ: one value, 2026-11-26; binning: 2026-11-26; trilepton thresholds: 2026-11-28 night; appendix merge: done 2026-11-26).

## 2026-11-25 (steps 1 and 2 launched)

- **Step 1, dimuon legs:** tnp_tamsa config `config/HcToWA_MuonTrig_2024.py` (KNU tnp_tamsa): the muon ID setup (`HcToWA_Muon_2024.py`: tag, ntuples, fit model, MC) with the probe required to pass our tight ID; numerators `probe_Mu17Leg1`, `probe_Mu8Leg2`; |eta| [0, 0.9, 1.2, 2.1, 2.4] x corrected pT (Mu17 [10, 14, 16, 18, 20, 25, 30, 40, 50, 100, 200], Mu8 [10, 15, 20, 25, 30, 40, 50, 100, 200]); method `softfit` (counting where a bin has < 100 effective pass or fail entries); systematic sets as the ID SFs (tag iso, mass bins, fit range, alt signal MC, alt background), tag-iso expressions keeping the tight-probe requirement. Condor via `hcto_prod/tnp_prod/run_trig_legs.sh`.
- **Step 2, analyzer `MeasTrigEff`** (`HcToWA_Analyzers`), modes by user flag: `MeasElLegs` (Muon0/1), `MeasMuLegs` (EGamma0/1), `MeasDblMuPair` (Muon0/1), `MeasEMuPair` (MuonEG); MC (TTLL powheg, DY 2J to ee/mumu/tautau) with all modes. Leptons as DiLepton (our loose/tight IDs, corrected pT); e-mu = exactly one loose = tight muon and electron, dR > 0.4; dimuon pairs = two tight muons, no loose electron, OS, pT > 20/10, m > 50, dR > 0.3. Histograms in |eta| (electron |eta_SC|) and pT (1 GeV bins up to 60 GeV), OS/SS, corrected/uncorrected pT, MC with and without the reference trigger; pairwise filters vs the larger |eta| and the leading pT. Implements T4-T7 (bit 6 AND bit 0 electron legs; bit-6-only and unconditioned variants stored). Production `hcto_prod/submit_trig.sh` -> `SKNanoOutput/MeasTrigEff/<flags>/2024/`.
- **Finding (T5, two-file tests):** the conditioned and unconditioned electron-leg denominators are identical: a tag muon passing IsoMu24 with pT > 26 GeV essentially always passes the e-mu muon leg, so the double counting B2G-25-013 risked is negligible in this tag setup (confirmed <= 3e-4 on the full production). Bit 0 changes Ele12 by about -1% (MC).
- **Finding (T2 alternative MC):** no tt dilepton amc@NLO sample in 2024 (`TTLL_Bin-MLL-*_amcatnlo` is tt + Z/gamma* -> ll; the TTto2L2Nu powheg tune / CR variants are not in our RNTuples), so the alternative MC is DY 2J only, as in B2G-25-013 (made reference only, 2026-11-26).

## 2026-11-25 (T7: reference triggers)

- **Decided (user):** muon legs with `HLT_Ele30_WPTight_Gsf` (bit 18, offline e pT > 32 GeV), as in the B2G-25-013 code (its AN text said Ele32); electron legs with `HLT_IsoMu24` (bit 3, pT > 24; offline mu pT > 26 GeV). Ele30 gives more statistics, a path-specific matching bit, and is the trigger of our Z->ee region. All decisions T1-T7 of `PLAN_Trigger.md` settled.

## 2026-11-25 (T6: pairwise filters)

- **Decided (user):** inclusive efficiency per filter with statistical (+) alternative-MC uncertainty (B2G-25-013: one hardcoded number per era, no uncertainty), and binned in the larger |eta| of the pair (and pT) as a check. Revised 2026-11-26 (step 2 decision (4)): one inclusive value each, DY reference only; the binned spread enters the DZ uncertainty (2026-11-26, closure is a check). DZ (|dz| < 0.2 cm at HLT) is expected to lose efficiency mainly for forward / low-pT pairs; Mass3p8 ~1 for our selections.

## 2026-11-25 (T5: electron-leg definition)

- **Decided (user):** electron leg = bit 6 AND bit 0 (+ pT threshold); B2G-25-013 used bit 6 alone, which an electron passing only the early filters of the leg also carries. Electron-leg denominator conditioned on the tag muon passing the same path's muon leg (bit 5, pT > 23 for Ele12, > 8 for Ele23): the e-mu electron-leg filters run only after the muon leg (HLT_2024v14 path sequences), so B2G-25-013's unconditioned electron-leg efficiency included the muon-leg inefficiency, which the per-event product then counted again. Both variants are stored.

## 2026-11-25 (T4: probe pT)

- **Decided (user):** corrected pT for the trigger legs, consistent with the ID SFs (B2G-25-013 used `OriginalPt` for the muon legs). Noted: the HLT acts on online pT, closest to the uncorrected offline pT; with corrected pT the MC turn-on is broadened by the smearing and the data turn-on shifted by the scale, which can bias the SF within a bin near the thresholds; the uncorrected pT is stored too (comparison for Ele23: 2026-11-27).

## 2026-11-25 (T3: uncertainty in the fit)

- Superseded by 2026-11-25 (T3 revised: one nuisance per SF) and 2026-11-26 (closure is a check): the original choice was grouped leg nuisances plus a flat closure term per channel, instead of B2G-25-013's flat 2% / 3% (whose 2022-2023 e-mu DY closure was off by 3-5%).

## 2026-11-25 (T2: leg-efficiency uncertainties)

- **Decided (user):** e-mu legs = statistical (Clopper-Pearson for data; weighted binomial for MC; B2G-25-013 treated numerator and denominator as independent) (+) alternative MC (alt-MC part superseded 2026-11-26: DY reference only). AltTag dropped (Statistics Committee: no tag-selection variations); replaced by two checks assigned only if significant: same-sign subtraction in data, and the reference-trigger bias in MC (neither assigned, 2026-11-26). Dimuon legs: the ID-SF fit systematics. Pairwise filters: statistical (+) DZ spread (2026-11-26).

## 2026-11-25 (T1: per-event efficiency)

- **Decided (user):** the per-event trigger efficiency is the true OR of the paths, built from per-object leg probabilities: nesting within an object (Mu23 => Mu8, Ele23 => Ele12, Mu17 => Mu8, exact for pT-threshold legs) and independence between objects (tested by the MC closure); enumeration of the 3^N object states; e-mu closed form eps = [M23 E12 + M8 E23 - M23 E23] x eps_DZ. Replaces B2G-25-013's pT-picked legs (which used El12 x Mu8 when both leptons were above 25 GeV, a combination no path requires) and covers the mu mu mu case missing from the AN-25-154 formula (mu1 passing only Mu8 with mu2 passing Mu17).

## 2026-11-25 (survey for phase 2.4; plan `PLAN_Trigger.md`)

- **Paths in 2024** (`SKNanoAnalyzer/data/Run3_v15_Run2_v15/2024/Trigger/HLT_Path.json`; datasets from cvmfs `CMSSW_15_0_2/src/HLTrigger/Configuration/python/HLT_2024v14_cff.py`, one menu version): Muon0/1: `IsoMu24`, `Mu17_TrkIsoVVL_Mu8_TrkIsoVVL`, `_DZ`, `_DZ_Mass3p8`; MuonEG: `Mu23_..._Ele12_..._DZ` and non-DZ, `Mu8_..._Ele23_..._DZ` and non-DZ; EGamma0/1: `Ele30_WPTight_Gsf`, `Ele32_WPTight_Gsf`. All HLT bits and all `TrigObj_*` branches are in our RNTuples. No prescale information for the reference paths (all entries carry the full 109.82 fb-1).
- **Filter bits, NanoAODv15** (`CMSSW_15_0_X PhysicsTools/NanoAOD/python/triggerObjects_cff.py`; identical in all 15_0_X for the bits used): muon (id 13) 0 TrkIsoVVL, 1 Iso, 3 1mu, 4 2mu (`hltDiMuon*Filtered*`), 5 1mu-1e; electron (id 11) 0 CaloIdL_TrackIdL_IsoVL (`*CaloIdLTrackIdLIsoVL*TrackIso*Filter`), 1 1e WPTight, 6 1e-1mu (bit 5 in NanoAODv12), 18 Ele30 only. Electron trigger objects require the pixel match. Consequences: Mu17 vs Mu8, Mu23 vs Mu8, Ele23 vs Ele12 only by the trigger-object pT; bit 4 matches the iso, DZ and Mass3p8 filters together and the Mu17/Mu8 pT filters match no bit; DZ and Mass3p8 only from path-decision ratios; e-mu electron filters run only after the muon leg, and the e-mu L1 seeds need an EG object, so e-mu legs need e-mu events with a single-lepton reference trigger.
- **Existing code:** DiLepton requires path decisions only (DIMU `Mu17_Mu8_DZ_Mass3p8`, EMU OR of the two DZ paths, ZEE `Ele30`) and had no dilepton trigger SF (proxy EGM `Ele30` SF in ZEE only). Our MuonTnPProducer stores `probe_Mu17Leg1`, `probe_Mu8Leg2` (bit 4, pT > 17 / 8), `probe_Mu23EMuLeg`, `probe_Mu8EMuLeg` (bit 5), `probe_IsoMu24`; ElectronTnPProducer stores `probe_Ele23EMuLeg`, `probe_Ele12EMuLeg` (bit 6), `probe_Ele32`; matching dR < 0.1. SKNano 2.0 has `TrigObjView::FilterBits()` and `MatchViewsToTrigObjs`, no named-bit API; POG trigger JSONs for 2024 cover IsoMu24/Mu50 only (MUO) and single-electron paths (EGM).
- **B2G-25-013 method** (AN-25-154 `Sections/Trigger.tex`, `Appendix/Trigger.tex`, `SystUnc.tex:54`; old SKNano `MeasTrigEff.cc`, `ClosDiLepTrigs.cc`, `MyCorrection.cc:667-866`; V3 `MeasTrigEff/python/{measEMuLegEff,measPairwiseEff,closTrigEff}.py`): dimuon legs by TnP fits (IsoMu24 tag, bit 4 + pT); e-mu legs by the reference-trigger method with cut and count (IsoMu24 tag for electron legs, Ele30 tag for muon legs; TTto2L2Nu MC; uncertainties: stat, AltTag, alternative MC DY); pairwise filters from path ratios, one number per era, hardcoded without uncertainty (e.g. Run 3 DZ_Mass3p8 SF 0.9993-0.9998); per-event efficiency from the AN formulas with "same object" leg correlation; in the fit a flat 2% (dimuon) / 3% (e-mu) by era from the MC closure. Closure: dimuon within ~0.1-2%; e-mu Run 3 DY off by 3.2-4.6% (2022EE-2023BPix).
- **AN vs code mismatches in B2G-25-013** (to avoid repeating): e-mu event efficiency picks legs by pT and uses El12 x Mu8 when both leptons are above 25 GeV (not the AN formula, not the OR of the paths); pairwise pass = path decision (AN: both muons matched to the filter objects); Run 3 muon-leg tag Ele30 in the code vs Ele32 in the AN; pairwise efficiencies without uncertainty; the AN's "statistical uncertainties" on the closure expectation are the propagated leg uncertainties.
