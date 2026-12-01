# BOARD

Feasibility study of B2G-25-013 with the **2024 data set alone** (NanoAODv15, RNTuple, SKNano 2.0 at KNU). Decisions
and their reasons are in `docs/LOG_<Section>.md`, plans in `docs/PLAN_<Milestone>.md`; this board only tracks state.
Updated 2026-12-02.

## Done

- **0** SKNano 2.0 at KNU (container-less, local patches in `LOG_Computing.md`), input view, `CommonSampleInfo.json`
  for 127 MC samples + 5 data PDs, 2024 luminosity 109.82 /fb (`LOG_Dataset.md`).
- **2.1** Skims Skim_TriLep and Skim_FakeRate, 2026-11-27 (`LOG_Computing.md`).
- **2.2** DiLepton control regions with all corrections: data/MC DIMU 0.992, EMU 0.957, ZEE 0.983 (`PLAN_DiLepton.md`).
- **2.3-2.5** Lepton ID SFs (`PLAN_LeptonID.md`); trigger SFs, closure checks pass (`PLAN_Trigger.md`); b-tag
  efficiencies of our selection (HcToWA map, approved 2026-11-28, `LOG_ObjectID.md`).
- **3.1-3.3** Fake rates and MC closure (mu mu mu pass, e mu mu yield test fails at 1.07 sigma, kept) (`PLAN_BkgEst.md`).
- **3.4** ConvSF on the final production: e mu mu 0.758 +- 0.078, mu mu mu 0.946 +- 0.126 (used in v3); e e mu ZG
  region 0.648 +- 0.151 (`PLAN_ConvSF.md`, `LOG_BkgEst.md`).
- **3.5-3.6** WZ: no N_jet SF, 12% lnN correlated between channels; Z+fake CR 0.987 / 0.997, WZ CR 0.915 / 0.920
  (`LOG_BkgEst.md`).
- **SB eemu** (e e mu sideband, renamed from "ttZ CR", user 2026-11-30): final validation of the background model,
  data/prediction 0.95; saturated GoF with the full shape systematics (SB RNTuples, SKNano 1114328), p = 0.91 / 0.18 /
  0.69 / 0.34 / 0.094 (m(ee), m(eemu), muon pT, N_jets, N_b) (`LOG_BkgEst.md`, `LOG_Result.md` 2026-12-01).
- **4** Signal at mH+ = 130 GeV, templates, mA interpolation (376-point fine grid, closure 0.95-1.06) (`PLAN_Signal.md`,
  `LOG_TmpCnstrct.md`).
- **6.1** Baseline expected limits (v3, `HcToWABTagEff_v3`): 0.96-2.3e-6 off the Z, 5.8e-6 at mA = 90; ratio to
  B2G-25-013 1.06-1.65; impacts, Asimov GoF, signal injection (v2, no bias) (`LOG_Result.md`).
- **Tools:** plotting library `Common/Tools/plotter.py` (`PLAN_Plotting.md`); analyzer optimization validated on KNU
  (bit-identical, TriLepton CPU x0.38) (`PLAN_Optimization.md`).
- **5, 6.4** ParticleNet v2 (3 mA bands x 5 folds, test AUC 0.81-0.85), offline scoring (friend RNTuples), fixed 20%
  background WP: Combined expected limits / Baseline 0.56-0.85 for all 23 points MA15-125, / B2G-25-013 0.62-1.18
  (`LOG_Result.md` 2026-12-01, SignalRegionStudy `docs/PORT.md` section 11). Pass / fail categories (user
  proposal): Combined / pass-only 0.89-0.98, / Baseline 0.55-0.76 at the 23 points (`LOG_Result.md`).
- **ParticleNet interpolation (option A, Baseline seeds)** steps 5.1-5.5: seed scores and working points (88),
  threshold-aware efficiency model (LOO 0.2-1.6% rms, members <= 0.7%) (`LOG_TmpCnstrct.md`, `PLAN_ParticleNet.md`);
  pass / fail limits on the 376-point grid (condor): closure vs direct MC 0.96-1.11, / Baseline interp 0.52-1.05
  (median 0.69), / B2G-25-013 median 0.92 below 80 GeV, 1.14 at 80-100 (`LOG_Result.md` 2026-12-01). Nonprompt
  pass / fail migration lnN (envelope) (`LOG_SystUnc.md`).
- **AN-26-267** complete for the feasibility study (an-writer, 2026-12-01): ParticleNet interpolation and pass / fail
  (TmpCnstrct `ssec:PNInterp`, `ssec:PNPassFail`; SystUnc `ssec:SystPN`; Result `ssec:LimitsPF`), abstract,
  Introduction, Conclusion, ChangeLog; full build 187 pages, no undefined references. Not committed (AN repository).
- **6.1 / 6.3 with ParticleNetPF** (2026-12-02): B2G tests at MA30/60/90/110 (fit diagnostics, impacts, injection,
  backgrounds x10, Asimov GoF) on the pass / fail datacards, in the AN as the primary tests (Baseline kept as the
  reference); impacts of the ParticleNet nuisances (migration terms lead at MA90). AN full build 195 pages
  (`LOG_Result.md`, `LOG_SystUnc.md` 2026-12-02, `PLAN_ParticleNet.md` 6.4).
- **Cleanup** (2026-12-02): duplicate plots and KNU result copies removed, old KNU stash dropped (`LOG_Computing.md`).

## On-going

- KNU dCache disk failure until ~2026-12-07 (`LOG_Computing.md`): jobs read the re-copied inputs
  (`SKNanoOutput/TriLepton_KNUrecopy`).

## Next step

1. User: review of the final AN and the open decisions below (the AN keeps them as TODOs).
2. Open checks of the pass / fail B2G tests: MA30 injection at r = 0 (pull width 0.78) and backgrounds x10 (pull mean
   -0.18 +- 0.05); pass / fail shape-nuisance templates; impact of `interp_eff_pnet` at a grid point.
3. Next iteration (user, after the limits): eps_p treatment, prompt subtraction of the fake rates, DYGto2LG with a DY
   overlap removal on the parent photon; DY in the nonprompt class, longer ParticleNet training.

## Open user decisions

- Feasibility verdict (PLAN 6.4): the AN states the comparison with B2G-25-013, the verdict is a TODO.
- Nonprompt pass / fail migration size: envelope with DY (set) or TT-only closure (`LOG_SystUnc.md`).
- SB eemu: conversion SF applied to e e mu (proposal: the e e mu ZG value 0.65 +- 0.15); nonprompt / conversion
  uncertainties in its distribution tests (AN-25-154's 30% / 20% or the 2024 nuisances) (`LOG_BkgEst.md`).
- tt cross-section reference and uncertainty (placeholder 1.044) (`LOG_SystUnc.md`, `LOG_Result.md`).
- Interpolation nuisances: cover the frozen-n vs free-n fit difference, or the limit-level closure is enough
  (`LOG_TmpCnstrct.md`).
- Lepton ID SFs: review of the SF maps and the final check in the DiLepton regions; electron SF uncertainty above
  300 GeV (`LOG_ObjectID.md`).
- Pileup: 2024 recommendation and the residual nPV shift (`LOG_ObjectID.md`).
- Samples (PLAN 0.3, `LOG_Dataset.md`): DY 10-50 cross section (XSDB per-flavour records lack the /3), s-channel
  single top (2.360 / 1.477 vs AN-25-154's 3.7 / 2.322), gg->ZZ / gg->ZH samples, signal NanoAOD global tag, brilcalc
  check of the processed lumi sections.
- Smaller: signal PDF prescription for the Hessian set 325300 (envelope vs quadrature, < 0.1%) (`LOG_SystUnc.md`);
  Ele23 turn-on SF dependence on the pT definition (`LOG_Trigger.md`).

## Phase index

Used by the `%% TODO` tags in AN-26-267 (e.g. "PLAN 2.6").

| Phase | Scope |
|---|---|
| 0 | SKNano at KNU: install (0.1), input view (0.2), sample metadata (0.3), condor smoke test (0.4) |
| 1 | HcToWA analyzers ported to an SKNano 2.0 analysis module |
| 2 | Objects and efficiencies: skims (2.1), DiLepton (2.2), lepton ID SFs (2.3), trigger (2.4), b-tag efficiency (2.5), jet requirements with the PUPPI fix (2.6) |
| 3 | Backgrounds: fake rates (3.1), prompt rates / matrix method (3.2), closure (3.3), ConvSF (3.4), WZ with FxFx (3.5), single-source normalization uncertainties (3.6) |
| 4 | Signal at mH+ = 130 GeV: shape fits (4.1), grid density (4.2), A-candidate assignment (4.3) |
| 5 | ParticleNet: retrain with 2024 (5.1), parameterized in mA (5.2), output categories (5.3) |
| 6 | Statistics: 2024-only expected limits (6.1), combination option (6.2), uncertainty breakdown and LEE (6.3), feasibility verdict (6.4) |
- Old local data (`/mnt/SKNanoOutput_Run3`, not duplicates): delete `HcToWABTagEff_v1` (45 MB),
  `ParticleNet/2024/datasets/v1` (2.1 GB), `Validation/TriLepton` (4.8 GB)? (`LOG_Computing.md` 2026-12-02).
