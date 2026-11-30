# PLAN: Signal, templates and Baseline limits (phases 2.5, 4, 6.1)

Plan of 2026-11-27 for the step after the background estimation (user, 2026-11-27: signal and limits with the
Baseline selection before ParticleNet).

**Status: done 2026-11-29.** b-tag efficiencies installed (2026-11-28, `LOG_ObjectID.md`); SR tree mode, systematic
lanes and signal sums (SKNano step A, `LOG_Computing.md` 2026-11-28); gates G1-G3 passed (2026-11-28); mA
interpolation gate passed (user, 2026-11-28, `LOG_TmpCnstrct.md`); Baseline expected limits on the v3 templates
(SignalRegionStudy output tag `HcToWABTagEff_v3`, `LOG_Result.md` 2026-11-29). Open follow-ups are in `docs/BOARD.md`.

## Decisions (user, 2026-11-27 unless dated otherwise)

- **Order:** b-tag efficiencies -> signal at mH+ = 130 GeV -> expected limits with the Baseline selection (SR without
  ParticleNet) -> ParticleNet (phase 5) with the same templates.
- **Method:** binned shape templates of `docs/previous_analysis/ChargedHiggsAnalysisV3/SignalRegionStudyV4`: DCB fit of
  the signal per mass point and channel -> x0, sigma_eff = sqrt((sigma_L^2 + sigma_R^2) / 2); window x0 +- 10 sigma_eff
  (lower edge >= 12 GeV); n_core uniform bins in +-5 sigma_eff plus one sideband bin on each side; n_core scanned
  15 -> 5 until every background bin has n_eff >= 5 (`template_utils.py:298`, `binned_template_core.py:470`).
- **mu mu mu A candidate:** the previous rule is nominal: the higher-mass opposite-sign pair iff mH+ >= 100 GeV and
  mA >= 60 GeV, else the lower-mass pair (`SignalRegionStudyV4/python/preprocess.py:327`). Other options are studies.
- **SR data stay blinded:** expected limits on Asimov data only.
- **S1 b-tag efficiency selection: (a), the previous method** (`MeasJetTagEff.cc`): tight e mu or >= 2 tight mu, >= 2
  jets (tight ID, pT > 20, |eta| < 2.5, dR > 0.4 to loose leptons); hadron flavour; weight gen x norm x PU; |eta| {0,
  0.8, 1.6, 2.1, 2.5} x pT {20, 30, 50, 70, 100, 140, 200, 300, 600, 1000}; UParT Medium only; TTLL; an option of
  DiLepton (MeasBTagEff); cross-check (b) from the TriLepton production. Map approved by the user 2026-11-28.
- **S2 mass points: (b), the mA interpolation of the previous study** (`SignalRegionStudyV4/docs/interpolation/WORKFLOW.md`)
  on the 23 generated points MHc130_MA15-125, reduced to fits in mA at mH+ = 130 GeV, same model choices, within-study
  RMS uncertainties. Gate (user): interpolation uncertainties first; **passed 2026-11-28** (LOO norm 1-4%, peak
  0.03-0.04 sigma, width 1.5-2.1%).
- **S3 producer and format:** tree mode in TriLepton (flag `SRTree`), SKNano RNTuple per systematic with the previous
  fields (`mass`, `mass1`, `mass2`, `pT`, `weight`; signal adds the matched A pair), read directly by the chain with
  ROOT 6.36 (no TTree conversion).
- **S4 systematics: the full previous list where 2024 inputs exist**, reusing the DiLepton lanes: PileupReweight,
  MuonEn, MuonRes (new), MuonIDSF, ElectronEn, ElectronRes, ElectronIDSF, ElectronRecoSF, trigger SFs as shape
  (EMuTrigSF e mu mu, DblMuTrigSF mu mu mu), JetEn (total), JetRes, UnclusteredEn, BtagSF_{HF,LF}{corr,uncorr}; lnN:
  lumi (S6), nonprompt (S5), conversion 10.3% / 13.3% (ConvSF total), WZ 12% correlated, ZZ 4.2%, ttW 12%, ttZ 7.5%, ttH 10%, tZq
  3.5%, others 50%; autoMCStats; no top pT. Object variations as separate RNTuples, weight variations as fields of the
  Central RNTuple.
- **S5 nonprompt nuisances: F1 as decided** (`PLAN_BkgEst.md`): one shape nuisance per lepton flavour, shared by the
  channels, from that flavour's Total_Up / Total_Down rates (weight fields `weight_NonpromptMu_{Up,Down}`,
  `weight_NonpromptEl_{Up,Down}`). No extra lnN.
- **S6 luminosity (user, 2026-11-28):** `lumi_2024` lnN 1.016 (LUM 2024 preliminary, CERN-CMS-DP-2026-003); luminosity
  109.82 /fb (PPD).
- **S7 chain environment:** CMSSW_16_0_0 (ROOT 6.36.07) + Combine v11.1.0, always a clean build; no CombineHarvester.
- **S8 signal normalization:** limits on B_sig only (signal yield = 2 sigma(tt) x B_sig x acceptance); lnN on the
  signal with the tt cross-section uncertainty (923.6 pb NNLO+NNLL); muF, muR, 100 PDF members + alpha_s, ISR / FSR as
  shape nuisances normalized at generator level (sum of weights over all generated events: acceptance effect kept,
  inclusive effect covered by the tt lnN).
- **Comparison** with the 2022-2023 expected limits of B2G-25-013 as they are (no luminosity scaling, user 2026-11-27).

## Final design (SignalRegionStudy)

- Own repository `github.com/choij1589/SignalRegionStudy` (`main`), submodule `SignalRegionStudy/` here, KNU clone
  `/d0/scratch/choij/SignalRegionStudy`. CMSSW_16_0_0 inside it on KNU (git-ignored, `scripts/setup_cmssw.sh`); locally
  `~/local/workspace/CMSSW_16_0_0` (symlink `Common/CMSSW_16_0_0`) in the el9 container (apptainer with
  `--no-mount bind-paths`). `env.sh` looks for `$SRS_CMSSW_BASE`, then `<module>/CMSSW_16_0_0`, then
  `<module>/../Common/CMSSW_16_0_0`. One era 2024, channels SR1E2Mu, SR3Mu, Combined.
- Outputs (user: option (a)): condor jobs copy templates, datacards, workspaces and Combine outputs to
  `/pnfs/.../SKNanoOutput/SignalRegionStudy/2024/` (xrdcp); limit JSONs pushed to git.
- Plots (user): made locally in ChargedHiggsAnalysisV4 with `Common/Tools/plotter.py`; no plotting in
  SignalRegionStudy and none on KNU.
