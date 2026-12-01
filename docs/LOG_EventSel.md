# LOG: EventSel

Decisions and findings for the Search strategy and event selection section of AN-26-267: baseline selection, signal and control region definitions, signal-region yields and cutflow, signal-model text (shared with TmpCnstrct), on-Z discrimination (ParticleNet). Newest entry first.

## 2026-12-01 (AN: ParticleNet classifier, an-writer)

- **AN** `Sections/EventSel.tex`: `ssec:OnZ` retitled "Background discrimination with ParticleNet" (label kept) and written
  for the 2024 parametric networks (full mA range, previous per-point classifiers not used); `ssec:ParticleNet` (bands,
  training trees and classes, promotion, band membership and mA draw, `tab:PNTraining`, graph / model / hyperparameters,
  loss `eq:PNLoss` with Delta_k, 5-fold cross-training, training performance, `fig:PNTraining`, offline scoring); new
  `ssec:PNDataCheck` (P5 data check, `fig:PNDataCheck` at MA30/60/95/115); `ssec:SBeemuPN` now planned work. Intro
  and baseline-selection sentences no longer say "on-Z" only. `Appendix/EventSel.tex` `ssec:appendix-ParametricPN`:
  `tab:app-PNPoints` (per point window AUCs, dCor, KS) and `fig:app-PNPromotion` (WZ / ZZ x 2 channels: n_b, leading
  b-jet pT, leading-jet pT). `Sections/Dataset.tex`: "these background samples are also used in the training" corrected
  to the training samples of `ParticleNet/configs/classes.json`.
- **Sources:** `ParticleNet/configs/{bands,classes,training}.json`, `python/{model,losses,windows,pnet_io,promotion,score,train}.py`;
  `ParticleNet/results/2024/training.{txt,json}` (12:46); `/mnt/SKNanoOutput_Run3/ParticleNet/2024/datasets/v2/summary.json`
  (entries per band and class), `models/v2/<band>/net<j>/history.json` (lr 1e-4 at all epochs, best ES loss at epochs
  116-120, ES AUC +0.003-0.006 from epoch 100 to 120); `plots/AN/2024/promotion/promotion_summary.json` (207366 genuine,
  n_b fractions within 0.0042). Figures copied to `docs/AN-26-267/Figures/EventSel/2024/ParticleNet/{training,datacheck,promotion}/`.
- **Numbers:** test AUC 0.842-0.850 / 0.813-0.822 / 0.833-0.839 (belowZ / onZ / aboveZ), train - test <= 0.007; window AUC
  all-bkg 0.76-0.84, diboson 0.77-0.91, ttX 0.64-0.81; max dCor 0.12 for mA >= 80, up to 0.26 below (Delta_2 for mA < 60;
  Delta_1 < 0.07 there); min KS p 0.002-0.17 (minimum of 20 tests per point).
- **Mismatches / findings:**
  - `bands.json` aboveZ is [100, 155) (the 2024 grid stops at 125); the AN writes 100-125 GeV.
  - `build_dataset.py` docstring still describes the old nonprompt class (TTLL + TTLJ + DY 2J, weights <= 0 dropped);
    `classes.json` (TTLL only, signed weights, user 2026-11-30) is what ran. The AN follows `classes.json`.
  - `docs/PLAN_ParticleNet.md` status line still says "training v2 running".
  - Promotion plots: the ratio-pad y title is clipped ("moted / genuine", `plotPromotion.py`), cosmetic.
- **Open:** mass-sculpting plots of the background classes under score cuts (PLAN 5.3); ParticleNet scores in SB eemu
  (PLAN 5.3); DY in the nonprompt class (user, next iteration, PLAN 5.1); training not converged at 120 epochs
  (longer training or larger LR, user).

## 2026-11-29 (SR yields with the ConvSF of the final production, an-writer)

- **Updated** `Sections/EventSel.tex` `tab:SRYields`: conversion row and totals with the ConvSF of the final production (user decision 2026-11-29, `LOG_BkgEst.md`): the 2026-11-28 sums (ConvSF 0.75938 / 0.94744) rescaled by 0.75848 / 0.75938 = 0.99881 (e mu mu) and 0.94563 / 0.94744 = 0.99809 (mu mu mu).
- **Numbers (old -> new):** SR conversion e mu mu 51.36 +- 8.72 -> 51.29 +- 8.71 (table 51.4 -> 51.3), mu mu mu 17.77 +- 5.63 -> 17.74 +- 5.62 (table 17.8 -> 17.7); on-Z conversion 0.40 +- 1.32 / 0.58 +- 0.53 (unchanged); totals 1162.08 -> 1162.02, 1399.66 -> 1399.63 (table 1162 / 1400), on-Z 401.27 / 688.02 (unchanged). The SR values equal `TriLepton/results/2024/cr_summary.json#SR_<CH>.conv` (51.2949 / 17.7385) of the 2026-11-29 rerun. Fractions unchanged.
- **Mismatch fixed:** the text said the yields of `tab:BkgSRComposition` came from the production before; both tables now come from the final production with its ConvSF.
- **Open:** as in the entry below.

## 2026-11-28 (AN: section intro and baseline selection written, an-writer)

- **AN:** `Sections/EventSel.tex` section intro (SR and CRs referenced to `tab:TriLepRegions`, blinding statement, `tab:SRYields`, `tab:CutflowSR`) and `ssec:BaselineSel` (requirements from the code, comparison with AN-25-154); `Appendix/EventSel.tex` intro and subsection stubs. Not touched: `ssec:SignalModelling`, `ssec:OnZ`, `ssec:ParticleNet`.
- **Sources:**
  - Selection: local clone `~/Sync/workspace/SKNanoAnalyzer_Run3`, branch `HcToWA_Run3`, commit 6b1a017: `HcToWA_Analyzers/include/HcToWA/TriLepton.h:13-41`, `src/TriLepton.cc:498-716` (SelectLane, regions), `:948-951`, `include/HcToWA/HcToWABase.h:90-97`, `src/HcToWABase.cc:47-63, 101-127, 641-649, 655-689, 703-715`. The e mu mu and mu mu mu selection is the same at c657425, the code of the final production (`git show c657425:.../TriLepton.cc` lines 488-489, 539, 555, 562, 628, 636, 661); 6b1a017 adds the 2E1MU channel and refactoring only.
  - Yields: final production `SKNanoOutput/TriLepton/Run1E2Mu_Run3Mu_SRTree_RunSyst_BTagEffHists_HcToWABTagEff/2024/` (local copy). Recipe (local NanoV15, ROOT RDataFrame): for each group sum `weight` and `weight^2` of `SR_<CH>_Central` (MC) and `SR_<CH>_Nonprompt` (data MuonEG for 1E2MU, Muon0 + Muon1 for 3MU; LNT events only, no tight SR data exist in the files), on-Z = `(85 < mass1 < 95) || (85 < mass2 < 95)`; groups as `TriLepton/python/measConvSF.py` (DATA, DY2J + TTG = conversion x ConvSF, PROMPT categories: WZto3LNu, ZZto4L, ttX, others). Files without an `SR_<CH>_Central` RNTuple (DYto2E/2Mu/2Tau 2J, no SR events) are skipped. Cross-check: the RNTuple sums equal the integrals (with the flow bins) of `<CH>/SR/{Central,Nonprompt}/trilep_mass`; the same script on `Run1E2Mu_Run3Mu_V2` reproduces `TriLepton/results/2024/cr_summary.json#SR_*` exactly.
  - Cutflow: `<CH>/cutflow` bins 1-6 of the same files (bins 0-4: normalization weight w0 only, MC all-tight events; bin 5 = SR with the full weight; `TriLepton.cc:524-545, 638, 668, 866`).
- **Numbers (final production, 109.82 /fb, stat only; conversion and totals with the earlier ConvSF 0.7594 / 0.9474, updated in the entry above):**
  - e mu mu SR: nonprompt 620.29 +- 17.52, conversion 51.36 +- 8.72 (raw 67.63), WZ 76.98 +- 0.47, ZZ 43.20 +- 0.21, ttX 360.74 +- 1.85, others 9.51 +- 0.36, total 1162.08 +- 19.67. On-Z: 131.26 +- 7.38, 0.40 +- 1.32, 55.55 +- 0.40, 27.60 +- 0.17, 180.40 +- 1.44, 6.05 +- 0.27, total 401.27 +- 7.65.
  - mu mu mu SR: 780.25 +- 21.37, 17.77 +- 5.63 (raw 18.76), 107.60 +- 0.57, 47.85 +- 0.23, 433.52 +- 2.17, 12.66 +- 0.42, total 1399.66 +- 22.22. On-Z: 305.20 +- 13.84, 0.58 +- 0.53, 79.63 +- 0.49, 26.29 +- 0.17, 267.38 +- 1.81, 8.95 +- 0.35, total 688.02 +- 13.98.
  - Signal (r = 1, 5 fb) SR e mu mu / mu mu mu: MA15 15.77 / 23.26, MA30 18.85 / 27.92, MA60 27.95 / 42.49, MA90 27.12 / 44.54, MA110 23.28 / 38.45, MA125 21.48 / 30.91; on-Z: 0.099 / 1.120, 0.049 / 1.183, 0.046 / 2.160, 25.30 / 41.77, 0.248 / 2.384, 0.140 / 2.107. All 23 points in the SR: e mu mu 15.8-28.3, mu mu mu 23.3-44.9.
  - Nonprompt Total_Up / Down in the SR: e mu mu 759.6 / 497.8, mu mu mu 922.1 / 652.5 (see BkgEst).
- **Comparison with AN-25-154:** same lepton multiplicities, pT thresholds, trigger-safe cuts, charge and mass requirements, jet multiplicities, CR definitions (incl. the e e mu region, now SB eemu). Differences: PUPPI jets, UParT medium instead of DeepJet medium (no 2024 DeepJet SFs; LOG_ObjectID 2026-11-24), no b-tag WP comparison redone; all regions use the one 2024 dataset (the WZ CR was Run 3 only before); the SR data are blinded, so the AN-25-154 SR data/MC appendix plots and the "Observed" rows are not reproduced.
- **Findings:**
  - `tab:TriLepRegions` and the e e mu region text agree with the code of 6b1a017 (lepton counts, pT thresholds, trigger-safe cuts, OS ee 60-120 GeV, N_j >= 2, N_b >= 1, no MET cut, not blinded, Central + nonprompt lanes). In the code the two electrons have pT > 15 GeV and the muon pT > 10 GeV (25 GeV unless an electron has pT > 25 GeV); the AN follows the code.
  - The plateau cuts are applied to the lane pT after the momentum corrections ("raw pT" in the code comments means before the pT_corr scaling), consistent with `Sections/Trigger.tex`.
  - `tab:BkgSRComposition` from the V2 production: resolved 2026-11-28 late night / 2026-11-29 (`LOG_BkgEst.md`).
- **Open:**
  - Later phase (PLAN 2.6): b-tag WP comparison with UParT and jet requirements with the corrected PUPPI tune (N5); N-1 distributions of the baseline selection in simulation (no plots yet).
  - Later phase (PLAN 2.6): appendix SR distributions after the baseline selection, prediction only (to be made with `plotter.py`).
  - PLAN 4.1 (no output yet, kept as TODO): DCB vs Voigtian / double Gaussian comparison and per-point fit plots; SR3Mu_highM fit restricted to mA >= 60 GeV; 2024 per-sample yield scatter replacing the 8% (`LOG_TmpCnstrct.md` lists them as open).
  - PLAN 5 (later): ParticleNet subsections and the ParticleNet scores in SB eemu.
  - SB eemu yields: in `Sections/BkgEst.tex` since 2026-11-30 (`LOG_BkgEst.md`).
