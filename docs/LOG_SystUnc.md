# LOG: SystUnc

Decisions and findings for the Systematic uncertainties section of AN-26-267: the nuisance parameters of the datacards, their sources, sizes, correlation naming and impacts. Newest entry first.

## 2026-12-02 (AN: impacts with the ParticleNet pass / fail datacards, an-writer)

- **AN** `Sections/SystUnc.tex` `ssec:SystImpacts`: the ParticleNetPF impacts (Combined, Asimov r = 1, MA30/60/90/110)
  are the primary ones, with ranking paragraph and `fig:SystImpactsPF` (noMCStat, `Figures/SystUnc/2024/ParticleNetPF/`);
  the Baseline ranking kept under `\paragraph{Reference selection.}`, its figure `fig:SystImpacts` moved to
  `Appendix/Result.tex` (`ssec:appendix_impacts`). `ssec:SystPN`: the PLAN 6.3 TODO on the ParticleNet-nuisance impacts
  replaced by a pointer to `ssec:SystImpacts` and a narrower TODO (interp_eff_pnet impact at a grid point).
  `ssec:MCStatSyst`: prop_bin counts with pass / fail added (74-121).
- **Sources:** `SignalRegionStudy/results/json/impacts_asimov/ParticleNetPF/mc-signal/MHc130_MA*.Combined.impacts{,_filtered}.json`
  (2026-12-01 23:17, SRS d9a86da), ranked by `impact_r` with python3 (2026-12-02); plots
  `SignalRegion/plots/AN/2024/impacts/ParticleNetPF/` (plotImpacts.py, 07:39).
- **Numbers:** MA30/60/110: Norm_ttbar_xsec first (0.044), btag bc correlated 0.029-0.040, nonprompt_mu 0.029-0.042
  (Baseline 0.041-0.072), lumi 0.017-0.019, scale_j 0.013-0.031; np_migration 0.0033-0.0181 (largest SR3Mu at MA110,
  delta 0.40, constrained to 0.65). MA90: np_migration_SR3Mu 0.084 first, nonprompt_mu 0.071, np_migration_SR1E2Mu
  0.071, btag 0.069, pileup 0.058, Norm_others 0.051, Norm_ttZ 0.050, ttbar_xsec 0.044. prop_bin max 0.018 / 0.035 /
  0.078 / 0.017. Theory: ps_fsr <= 0.014, QCDScale <= 0.0022, pdf <= 8e-5. No `CMS_B2G25013_interp_eff_pnet_*` in the
  mc-signal datacards.
- **Open:** interp_eff_pnet impact at an interpolated point (PLAN 6.3); migration size envelope vs TT-only (user, PLAN
  6.2): with the envelope the migration terms lead the MA90 ranking; tt cross-section reference (user; the placeholder
  leads the ranking away from the Z).

## 2026-12-01 (AN: ParticleNet nuisances, an-writer)

- **AN** `Sections/SystUnc.tex`: new subsection `ssec:SystPN` "Uncertainties of the ParticleNet selection" (after
  `ssec:InterpUncSummary`, resolves its TODO on the ParticleNet interpolation nuisances) with paragraphs on the simulated
  backgrounds (no migration term, Asimov check), the nonprompt migration (method, k values, `tab:PNMigration` with TT /
  TT+DY / used delta, fail kappa, effect on limits), the interpolated efficiency lnN and the cut-induced shape terms; one
  pointer sentence after the naming paragraph of the section intro. References `ssec:OnZTemplates`, `ssec:PNPassFail`,
  `ssec:PNInterp` (created by the parallel TmpCnstrct agent; undefined in the section-only build).
- **Sources:** `SignalRegionStudy/python/{combinePassFail.py:78-100, makeBinnedTemplates.py:345-373}` (SRS eef0eb8);
  `configs/chain.json#particlenet.{np_migration, interp.eff_unc, interp.eff_unc_edge, interp.shape_add, bands}`;
  `results/json/pnet/2024/interp/eff_study.{txt,json}` (16:17); `results/interpolation/closure/loo_uncertainties.json`
  (Baseline scale / res, ceil 3 decimals: 0.036 / 0.029 / 0.030 and 0.016 / 0.022 / 0.019);
  `ParticleNet/results/2024/np_migration{,_dy}.txt` (16:30 / 16:32); the 23 local ParticleNetPF Combined datacards of
  `SKNanoOutput/SignalRegionStudy/2024/HcToWAPNet_v1` (np migration fail kappa SR1E2Mu 0.956-0.979, SR3Mu 0.903-0.977);
  the MA64 interp-signal test group (`param_signal.2024.<CH>.json#particlenet`, eff lnN 1.012 / 0.973, 1.016 / 0.969).
- **Numbers derived here:** fail-category kappa of the efficiency lnN over the 88 seeds, 1 - u eps / (1 - eps) with the
  seed eps of `eff_study.json` (0.537-0.795 e mu mu, 0.554-0.789 mu mu mu): 0.946-0.986 (e mu mu, min at edge seed 98),
  0.936-0.985 (mu mu mu, min at edge seed 96); enlarged interp terms hypot(Baseline, shape_add): scale 0.043-0.054
  sigma_eff, res 1.9-2.7% (Baseline 0.029-0.036, 1.6-2.2%). Checked: the chain.json sizes follow from the result files
  (eff_unc = ceil3(max(LOO interior rms, 0.01)); eff_unc_edge = max |LOO r| at MA75/80/95/100; np_migration = ceil2 of
  max(TT delta, TT+DY delta)).
- **Mismatches:**
  - `chain.json#particlenet._doc_np_migration` still describes the TT-only closure ("TTLL + TTLJ ... results/2024/
    np_migration.txt"), while the values are the envelope with the DY variant. Code doc only; the AN states the
    envelope.
  - The effect of the migration term on the limits (<= 1.1% / <= 3.9%) has no kept output file (only this log); quoted
    with this log as source.
  - The band in `pnet_interp_terms` is that of the member's mA, while eps is the seed's. Two members cross a band
    boundary (`configs/grid.json`): 79.5 (seed 80, onZ) and 99.5 (seed 100, aboveZ). They get the belowZ / onZ size and
    nuisance name (e mu mu 1.2 instead of 1.0%, mu mu mu 1.6 instead of 1.0% at 79.5; mu mu mu 1.0 instead of 1.3% at
    99.5), and they are correlated with the neighbouring band. Effect <= 0.6% on the signal yield; not stated in the AN.
    **Resolved in the code** (SignalRegionStudy `pnet_interp_terms`, 2026-12-01): the band is now the seed's, for the
    efficiency lnN and the cut-induced shape terms (`shape_add`, which also followed the member). The produced grid
    (HcToWAPNet_v1, condor 2257258) is not rerun: <= 0.6% on one lnN of two members, below the rRelAcc of 1%; a rerun
    would need a new output tag.
  - AN-25-154 replaced the width term of its ParticleNet interpolated templates; 2024 adds the cut-induced term in
    quadrature (user decision); AN-25-154 had no pass / fail categories, hence no migration term.
- **Open:**
  - user decision: nonprompt migration size, envelope with DY (in the datacards) or TT-only closure (PLAN 6.2);
    `%% TODO` in `ssec:SystPN`.
  - later phase: impacts of the ParticleNet-specific nuisances on the pass / fail limits (PLAN 6.3); `%% TODO` in
    `ssec:SystPN`.

## 2026-12-01 (ParticleNet: nonprompt pass / fail migration, efficiency interpolation)

- **Nonprompt migration** (user, option (a) of PLAN_ParticleNet 6.2): MC closure of the fake-rate method on the
  ParticleNet pass fraction, `ParticleNet/python/checkNonpromptMigration.py` -> `ParticleNet/results/2024/np_migration.txt`
  (TTLL + TTLJ) and `np_migration_dy.txt` (+ DY 2J). Tight passSR (weight_genpu) vs LNT N_b >= 1 x weight_fake, in each
  point's window with its cut. k = f_tight / f_LNT pooled per band: TT only e mu mu 1.10 / 1.13 / 1.02, mu mu mu 0.97 / 1.00 /
  0.89 (belowZ / onZ / aboveZ; smallest point errors 0.04-0.05); fail side 0.98-1.02. With DY the closure is not
  testable: DY MC has 0-26 tight events per window (negative or zero yields: mu mu mu MA110 / MA120 have none) while its
  LNT x fake weight predicts up to 146 events and passes the cut 2x as often as TT (0.27-0.29 vs 0.12 at mu mu mu MA110-120);
  k with DY: 1.05 / 0.93 / 1.00 (e mu mu), 1.15 / 0.87 / 0.61 (mu mu mu), errors 0.07-0.20.
- **Implementation:** lnN CMS_B2G25013_PNet_np_migration_<channel> on nonprompt, 1 + delta on pass, 1 - delta Y_pass / Y_fail on
  fail (nonprompt total kept), `nuisance edit add` in the ParticleNetPF cards (`combinePassFail.py`, delta from
  `chain.json particlenet.np_migration` per channel and band).
- **Sizes and effect on the Combined expected limits (23 points):** TT-only delta (e mu mu 0.11 / 0.13 / 0.05, mu mu mu
  0.06 / 0.06 / 0.12): limits change <= 1.1%; envelope incl. the DY variant (e mu mu 0.14 / 0.20 / 0.12, mu mu mu 0.16 /
  0.16 / 0.40): <= 3.9% (MA90), PF / pass-only stays 0.89-0.99. Set in chain.json: the envelope (conservative, proposal
  to the user).
- **Efficiency interpolation (user 2026-12-01: proposal accepted):** CMS_interp_eff_pnet lnN on the interpolated signal,
  per channel and band = LOO interior rms floored at 1%: e mu mu 1.2 / 1.0 / 1.0%, mu mu mu 1.6 / 1.0 / 1.3%; edge seeds
  (76, 78, 96, 98) e mu mu 2.4%, mu mu mu 4.3%. Shape: the cut terms (d_scale, d_res rms) added in quadrature to the
  Baseline CMS_interp scale / res (user).

## 2026-11-29 (v3 datacards, an-writer)

- `Sections/SystUnc.tex` src lines moved to `HcToWABTagEff_v3` (ConvSF of the final production, user 2026-11-29): lumi_2024 1.016 in all 69 v3 datacards (828 entries, grep); conversion lnN 1.103 / 1.133 unchanged (Total_Up/Central 1.1033 / 1.1328 of the installed `configs/convsf_HcToWA.2024.json`); `lowstat.json` and `binning.json` of v3 byte-identical to v1/v2, so the shape-to-lnN fallbacks and the yield-change table stay valid (conversion templates x 0.99881 / 0.99809 only).
- Impacts (v3): same ranking and text values as v2 (2026-11-28 night); src updated (MA60 nonprompt_mu 0.0720, prop_bin max 0.0518; MA90 nonprompt_el 0.1009; POI r = 1 -0.216/+0.241, -0.246/+0.265, -0.599/+0.616, -0.252/+0.273). FitDiagnostics constraints (v3): text unchanged (MA110 nonprompt_mu 0.591).
- **Mismatch:** `Figures/SystUnc/2024/MHc130_MA{30,60}_noMCStat.png` are the v2 renderings; v3 PNGs exist in `SignalRegion/plots/AN/2024/impacts/` (`%% TODO` added, copy pending, PLAN 6.1). Resolved: the AN copies are now md5-identical to the v3 PNGs (checked 2026-11-30).
- Open: as in 2026-11-28 late night.

## 2026-11-28 late night (consistency pass, an-writer)

- Checked `Sections/SystUnc.tex` against `SignalRegionStudy/configs/systematics.2024.json`: all names, types, groups and lnN values agree (lumi 1.016; conversion 1.103 / 1.133; WZ 1.12; ZZ 1.042; ttW 1.12; ttZ 1.075; ttH 1.10; tZq 1.035; others 1.5; ttbar xsec 1.044; e-trigger SR1E2Mu only, m-trigger SR3Mu only, e ID / reco SR1E2Mu only).
- The yield-change table cites the v1 templates: v1 and v2 `shapes{,_original}.root` are identical (4787 histograms at MA15/30/60/90/125, both channels), so it stays valid. The conversion lnN sizes are unchanged by the re-measurement on the final TriLepton production (1.1033 / 1.1328; `LOG_BkgEst.md`).
- Per-flavour nonprompt effect in the full SR (final production) is consistent with the template-window ranges of `ssec:NonpromptSyst`.
- **Open:** CMS-DP-2026-003 bib entry (no title in any local copy: `docs/CMS/LUM_LumiRecommendationsRun3.md:59` gives only the number and CDS record); ttbar xsec reference and uncertainty (user decision, placeholder 1.044); Hessian PDF prescription (user decision); pileup recommendation (user decision). Later items: see 2026-11-28 (first version).

## 2026-11-28 night (AN SystUnc updated, an-writer)

- **Luminosity** (`tab:SystUncSummary`, `ssec:ExpSyst`): 1.6%, `lumi_2024` lnN 1.016 on all simulated processes (`configs/systematics.2024.json#SR1E2Mu/SR3Mu.lumi_2024`; 828 entries in the 69 v2 datacards), LUM POG preliminary, CERN-CMS-DP-2026-003; 109.82 /fb from PPD kept. Later-phase TODOs: lumi_1/2/3 split for the combination (PLAN 6.2), brilcalc check of 109.82 vs 110.11 /fb.
- **Impacts on v2** (`ssec:SystImpacts`, 21:35; the four `*_noMCStat.png` of 21:36 in `Figures/SystUnc/2024/`): luminosity 0.018-0.019 away from the Z (v1: 0.022-0.024), 0.051 at MA90; nonprompt_mu 0.0407 (MA30), 0.059 (MA110); nonprompt_el 0.10 at MA90; b/c tagging 0.084 at MA90; PDF / alpha_s <= 9e-5. Ranking (v1, before the rerun): nonprompt mu first at MA60/90/110 (0.072, 0.18, 0.058); at MA30 the tt cross-section placeholder first (0.0437 vs 0.0405, `impacts_asimov/mc-signal/MHc130_MA30.Combined.impacts.json`).
- **Post-fit constraints from FitDiagnostics** (`results/json/fitdiag/mc-signal/*.fitdiag.json#s+b`, v2; `tab:app-FitDiagConstraints`): nonprompt_mu 0.57-0.77 (0.775 / 0.717 / 0.570 / 0.592), nonprompt_el 0.74-0.93 at MA60-110 and 0.99 at MA30, all other non-MC-stat >= 0.90 (min 0.905, pileup at MA60). Replace the constraints read from the impact fits.
- **Interpolation** (`ssec:InterpUncSummary`): the fine-grid limits (376 points, 88 groups of v2 interp-signal datacards with `CMS_interp_norm` lnN and `CMS_interp_{res,scale}` shape? on the signal) use the interpolated templates; the 23 simulated points do not.
- Open items of this entry: impacts on v2 (resolved above); yield changes from v1 templates (resolved 2026-11-28 late night: v1 = v2); the rest carried into the late-night entry.

## 2026-11-28 (S6 decided)

- **S6 (user):** `lumi_2024` lnN 1.016 (LUM 2024 preliminary 1.6%, CERN-CMS-DP-2026-003); the luminosity stays 109.82 /fb from PPD (the B2G/LUM page may not be up to date). `configs/systematics.2024.json` (SRS aafed83); limits rerun with output tag `HcToWABTagEff_v2` (cluster 2256095, 14:55).
- **B2G statistics tests** (pulls, blinded GoF with a measurement region, signal injection, F-test note): after the KNU downtime (user); done locally 2026-11-28 evening (`LOG_Result.md`).

## 2026-11-28 (LUM recommendation, copy in docs/CMS)

- **Source:** `docs/CMS/LUM_LumiRecommendationsRun3.md` (LumiRecommendationsRun3 TWiki, 2024 entry "updated Dec./2025", provided by the user 2026-11-28; identical to `docs/AN-26-267/docs/LumiRecommendationsRun3_CMS_TWiki.md`).
- **2024 alone:** preliminary uncertainty 1.6% (cite CERN-CMS-DP-2026-003, cds 2952191); brilcalc with `normtag_PHYSICS.json`. For a 2024-only datacard: one `lumi_2024` lnN 1.016 (replaces the 1.020 placeholder). The lumi_1/2/3 split (2024: 1.0020 / 1.0068 / 1.0144; 2023+2024 scheme 1.0161) applies only to combinations with 2022/2023 (PLAN 6.2).
- **Central value:** the LUM combination quotes 110.11 +- 1.77 /fb for the 2024 Golden JSON; we use 109.82 /fb (PPD table, `LOG_Dataset.md`), 0.26% lower. To check with brilcalc on our JSON (normtag_PHYSICS) before the final numbers.

## 2026-11-28 (AN: first version of the section, an-writer)

- **Written** `docs/AN-26-267/Sections/SystUnc.tex` (was empty headers): correlation naming (`_2024` per era, `_13p6TeV` per Run, no suffix for all periods, as AN-25-154); summary table `tab:SystUncSummary` (40 rows: name, type, processes, min-max yield change of signal and total background per channel over the 23 points); subsections nonprompt (`ssec:NonpromptSyst`), conversion (`ssec:ConvSFSyst`), WZ (`ssec:WZSyst`, 12% correlated), experimental (`ssec:ExpSyst`), theory (`ssec:TheoryUnc`), interpolation (`ssec:InterpUncSummary`), template statistics (`ssec:MCStatSyst`), impacts (`ssec:SystImpacts`, `fig:SystImpacts`).
- **Sources:**
  - `SignalRegionStudy/configs/{systematics.2024.json, chain.json, samplegroups.json}`, `python/{printDatacard.py, sample_reader.py, binned_template_core.py, makeBinnedTemplates.py, interpolation_config.py, param_signal.py}`, `scripts/runImpacts.sh`, `docs/PORT.md` (SRS 4cf23a2).
  - The 69 datacards, `lowstat.json`, and `shapes{_original,}.root` of `SKNanoOutput/SignalRegionStudy/2024/HcToWABTagEff_v1/templates/MHc130_MA*/Baseline/mc-signal/2024/` (local copy of /pnfs).
  - `SignalRegionStudy/results/json/impacts_asimov/mc-signal/MHc130_MA{30,60,90,110}.Combined.impacts.json`; `SignalRegion/plots/AN/2024/impacts/*_noMCStat.png` (13:39); `SignalRegionStudy/results/interpolation/closure/loo_uncertainties.json`.
  - The analyzer `~/Sync/workspace/SKNanoAnalyzer_Run3/HcToWA_Analyzers/src/TriLepton.cc:661` (c657425).
  - Yield changes computed with scratch scripts (`syst_sizes.py`, `np_sizes.py`, `shape_shift.py`, `pu_contrib.py`, NanoV15 ROOT 6.40) from the template integrals in the window.
- **Numbers** (v1 templates = v2 = v3 up to the conversion scale, see 2026-11-29):
  - Signal yield changes: b-tag bc correlated 2.1-2.5%; JES 0.8-2.2%; pileup 0.2-2.1%; electron ID 1.4-1.7%; EMu trigger +0.5 / -1.7%; muon ID 0.4-1.1%; electron reco 0.5-0.8%; DblMu trigger +0.2 / -0.2%; theory after the generator normalization: muF up to 0.7%, PDF and alpha_s up to 0.1%, ISR up to 1.0%, FSR up to 1.8%.
  - Muon scale moves the signal mean by at most 7e-5 relative; muon resolution changes the RMS by at most 0.3%.
  - Nonprompt yield changes: mu nuisance e mu mu +6..+13 / -5..-12%, mu mu mu +13..+21 / -12..-18%; el nuisance e mu mu +1..+19 / -1..-16%, mu mu mu 0. The nonprompt background is 37-73% (e mu mu) and 54-73% (mu mu mu) of the window background.
  - Impacts (Asimov, r = 1, v1 datacards with lumi 1.020): superseded by the v2 impacts (2026-11-28 night) and FitDiagnostics constraints. Still quoted from v1: MA90 Norm_others 0.10, ttZ 0.080, JES 0.077; signal theory impacts below 0.01; 28-47 autoMCStats parameters.
- **Mismatches / findings:**
  - Lumi placeholder 1.020 in the v1 limits: resolved by S6 (2026-11-28, v2).
  - **The unclustered-energy nuisance has no effect.** Its templates equal the nominal in every bin at all points, because the SR (`nJ >= 2 && nB >= 1`) and the dimuon mass do not use ptmiss. Kept in the datacards (harmless); the AN says so.
  - **The PDF prescription.** The signal uses lhaid 325300 (NNPDF31_nnlo_as_0118_mc_hessian_pdfas), a Hessian set. The code takes the bin-by-bin envelope (max/min) of the 100 members (`createEnvelopeHists`), as V4 did; AN-25-154 calls these "100 replicas" with an envelope "following PDF4LHC". PDF4LHC prescribes the quadrature sum for Hessian sets. Effect negligible (<= 0.1% yield, impact <= 2e-4). The AN states what the code does, with a user-decision TODO.
  - **Conversion fallback lnN.** Applied at 15 (e mu mu) and 17 (mu mu mu) points. It turns statistical fluctuations of the varied conversion templates into normalization terms, up to 1.30 (e mu mu) and 1.72 (mu mu mu) for pileup and up to 1.18 / 1.19 for JES. The pileup change of the total background (up to 5.7%) comes from these templates: SR1E2Mu MA30 conversion contributes +4.8 of +5.2%, SR3Mu MA20 +6.2 of +5.7%.
  - **The mu mu mu conversion nuisance name** is era-specific (`_SR3Mu_2024`); AN-25-154 shared it between Run 2 and Run 3. Matters only for a combination (PORT.md open point 6).
  - **SR3Mu nuisances with no effect:** `CMS_B2G25013_nonprompt_el_2024` in the SR3Mu nonprompt column (no electron); electron scale and resolution in SR3Mu below 0.05%. Harmless.
  - **gg -> H -> ZZ -> 4l** is in `others` (50%); AN-25-154 gave it 5% separately. The ttW, ttZ, ttH and tZq values are the 13 TeV values of AN-25-154.
  - **The muon resolution nuisance is new** (AN-25-154 had one "muon pT scale, resolution" row; the V4 config had the scale only).
- **Open:**
  - S6 (lumi): resolved 2026-11-28 (S6 decided).
  - information to log: the source of the tt cross-section lnN 1.044 and of the 923.6 pb citation (`chain.json` TODO) (PLAN 6.1).
  - user decision: PDF prescription for the Hessian set 325300, envelope or quadrature sum; negligible effect (PLAN 6.1).
  - user decision: 2024 pileup recommendation and the residual nPV shift (same item as `LOG_ObjectID.md`, PLAN 2.2).
  - next iteration: smoothing or symmetrizing the conversion fallback lnN terms, with the heavy-weight conversion events (`LOG_TmpCnstrct.md` 2026-11-28 evening: no smoothing this round) (PLAN 6.1).
  - interp-signal datacards with `CMS_interp_{scale,res,norm}_{SR1E2Mu,SR3Mu}_2024`: done 2026-11-28 night (fine grid). ParticleNet interpolation terms (PLAN 5.3).
  - later phase: correlation naming with 2022-2023, including the mu mu mu conversion (PLAN 6.2); grouped uncertainty breakdown (PLAN 6.3); JES sources split if JES leads after ParticleNet (PLAN 6.3); 13.6 TeV values of ttW, ttZ, ttH and tZq (PLAN 3.6); trilepton trigger closure (PLAN 2.4).
