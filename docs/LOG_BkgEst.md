# LOG: BkgEst

Decisions and findings for the Background estimation section of AN-26-267. Newest entry first.

## 2026-12-01 (AN: P5 data check written, an-writer)

- **AN** `Sections/EventSel.tex` new `ssec:PNDataCheck` (text and `fig:PNDataCheck`, MA30 / 60 / 95 / 115) from
  `ParticleNet/results/2024/datacheck.{txt,json}`: KS p < 0.05 in 5 of 46 (TTLL + TTLJ + DY; median p 0.42) vs 19 of 46
  (TTLL alone, incl. all ten mu mu mu windows at mA >= 80), DY 30-60% of the mu mu mu LNT MC there, pass fraction data
  0.12-0.22, data - MC +0.030 on average (-0.042 to +0.180). `BkgEst.tex` TODOs on the post-cut composition point to
  `ssec:OnZTemplates`.
- **Mismatch:** the entry below quotes "Sigma w data / MC 0.8-1.25 per window"; `datacheck.txt` gives 0.60 (MA15 SR1E2Mu)
  - 1.53 (MA20 SR3Mu), 0.68-1.27 for the 40 windows with at least 100 data events. The AN quotes the file values.
- **Open:** DY in the nonprompt training class (user, next iteration, PLAN 5.1).

## 2026-12-01 (ParticleNet P5 data check: nonprompt scores in loose-not-tight data)

- **Check** (`ParticleNet/python/plotDataCheck.py`; `ParticleNet/results/2024/datacheck.{txt,json}`, plots
  `ParticleNet/plots/AN/2024/datacheck/LR_<mp>`): LR_modified (class fractions and WP of
  `SignalRegionStudy/results/json/pnet/2024/wp/<mp>.json`) of the SR loose-not-tight data (`SR_<CH>_Nonprompt`, weight =
  fake-rate weight) vs the loose-not-tight N_b >= 1 MC (Train trees, weight_genpu x weight_fake, each event scored by
  the network of its test fold, scores `scores/v2_train`), per mass point (events in the template window) and channel.
- **TTLL alone** (the nonprompt training class, P5): 19 of 46 channel-points with KS p < 0.05, all in SR3Mu at mA >= 80
  and both channels around mA 45-80; data pass the WP more often (fraction 0.12-0.20 vs 0.07-0.19, mean +0.032).
- **TTLL + TTLJ + DY 2J:** yields agree with the data (Sigma w data / MC 0.60-1.53 per window, 0.68-1.27 for the 40 windows with >= 100 data events, without any normalization;
  fake rates closing), shapes agree: 5 of 46 with p < 0.05 (MA45 both channels, MA50 and MA55 SR3Mu, MA100 SR1E2Mu),
  median p 0.42; pass fraction data - MC +0.030 (range -0.04 to +0.18). DY is 30-60% of the mu mu mu loose-not-tight
  yield in the windows at mA >= 80 (TTLL 0.40-0.70), TTLJ negligible.
- **Conclusion:** the data sideband is modelled once DY fakes are included; the network, trained on TTLL fakes only (user
  2026-11-30), treats the DY fakes as less nonprompt-like, so they pass the WP more often. No bias in the limits: the
  nonprompt template and its efficiency after the cut come from the data sideband. Possible gain: DY 2J in the
  nonprompt class for the mu mu mu channel on and above the Z (user decision, next iteration).

## 2026-11-30 (ttZ CR renamed SB eemu, user; first e e mu results in the AN, an-writer)

- **Decided (user, 2026-11-30):** the e e mu "ttZ CR" is renamed the **e e mu sideband, SB eemu** (TeX `SB$_{\Pe\Pe\Pgm}$`): it is nonprompt-dominated (57%), not ttZ-enriched (18%). Role unchanged: final validation of the background model and measurement region of the B2G blinded GoF. Selection unchanged (SKNano be6e21f `TriLepton.cc:718` inReg[kTTZ]); the analyzer follows in SKNano 1114328 (region SB, `SB_2E1MU_<lane>` RNTuples with SRTree + RunSyst; the be6e21f outputs keep `2E1MU/TTZ`).
- **AN (not built, not committed):** `Sections/BkgEst.tex` (label `ssec:BkgEst_TTZCR` -> `ssec:BkgEst_SBeemu`; SB subsection with the 2024 composition (57% nonprompt, 30% ttX vs 53-56% / 31% in the SR), `tab:SBeemuYields` with the yields of the production entry below (total 684.1, conversion 6.2 with the e e mu SF; data/pred 0.95, 0.947-0.952 for any SF), `fig:SBeemu`; `ssec:ZGCR` e e mu paragraph with the measurement 0.65 +- 0.15, `fig:ZGCREEMu`, e e mu row in `tab:CvSF`), `Sections/Result.tex` GoF paragraph, wording in `Sections/{Dataset,Trigger,EventSel,Conclusion,ChangeLog}.tex` and `Appendix/EventSel.tex` (labels `ssec:TTZCR` -> `ssec:SBeemuPN`, `appendix:TTZCR` -> `appendix:SBeemu`). Figures from `TriLepton/plots/AN/2024/EEMu/` copied to `Figures/BkgEst/2024/{SBeemu,ZGCR}/`.
- **Findings:**
  - "+19 / -17%" is the fake-rate variation of the nonprompt estimate; on the total SB prediction it is +10.9 / -9.8% (AN quotes both). Data/pred 0.95 (stat. 3.9%) is inside.
  - The SB conversion background is not mainly ttgamma electron conversions (as the earlier text expected): truth gives 44% electron / 56% muon conversions (`eemu.json#truth.TTZ`); text corrected.
  - The SF is quoted 0.65 +- 0.15 (0.648 +- 0.151 in `eemu.txt`). The 1.5 sigma to mu mu mu treats the two uncertainties as uncorrelated, but both nonprompt components use the muon fake rates (partly correlated).
  - The EEMu plots carried the region label "ttZ CR" (`measEEMu.py:78`): resolved 2026-11-30, regenerated with the label "SB" (`LOG_Result.md` 2026-11-30).
- **Open:** which conversion SF applies to e e mu (user, PLAN 3.4; the SB numbers use the e e mu value, < 0.5% effect); chi2/ndf and p-values of the SB distributions (PLAN 3); SB uncertainties in that test (user, PLAN 3.4 / 3.6; the GoF nuisances are in `LOG_Result.md` 2026-11-30); further SB distributions in `appendix:SBeemu` (PLAN 3; measEEMu.py does not plot jets_1_eta); ParticleNet scores in SB (PLAN 5.3). SB GoF: done 2026-11-30 (`LOG_Result.md`).

## 2026-11-30 (e e mu production: ttZ CR and e e mu Z gamma region)

- **Production:** `KNU/hcto_prod/submit_eemu.sh`, SKNano be6e21f (validated against bcb270f), flags `Run2E1Mu,HcToWABTagEff`,
  Skim_TriLep_MuonEG (C-I) + the 63 MC samples of the final production, 114 jobs, all outputs (71 files) copied to local
  `SKNanoOutput/TriLepton/Run2E1Mu_HcToWABTagEff/2024/`. Script `TriLepton/python/measEEMu.py` (reuses measConvSF.py;
  results `TriLepton/results/2024/eemu.{txt,json}`, plots `TriLepton/plots/AN/2024/EEMu/`; the installed ConvSF is untouched).
- **e e mu ZG conversion SF: 0.648 +- 0.151 (23%)** (stat 0.104, nonprompt 0.107, theory 0.027); DYG set 0.310 +- 0.071.
  Yields: data 521, nonprompt 171.5, conversion 262.9 (before SF), ZZ 165.4, WZ 11.0, others 2.6. The conversion MC is 100%
  muon conversions (Z -> e e gamma*, gamma* -> mu mu), as expected: a cross-check of the mu mu mu SF 0.946 +- 0.126
  (difference 0.30, 1.5 sigma combined). The region is only ~50% conversion (ZZ and nonprompt each ~1/3 of the data).
- **ttZ CR (now SB eemu, entry above; e e mu, not blinded):** data 651; prediction 684-688 for any SF (nonprompt 392.8 (+74 / -67 from the fake-rate
  variations), ttZ 126.0, tZq 37.1, ttX total 207.2, WZ 52.6, ZZ 19.4, others 5.9, conversion 9.6 before SF);
  **data / prediction 0.947-0.952** (no SF / e e mu SF), well inside the nonprompt uncertainty (+19 / -17%).
  The region is nonprompt-dominated (57%), ttZ is 18%. Conversion MC in the ttZ CR: 44% electron / 56% muon conversions;
  the SF choice moves the prediction by < 0.5% (conversion ~1% of the prediction).
- **Open (user):** which conversion SF applies to e e mu (proposal: the e e mu ZG value 0.65 +- 0.15, measured in the same
  channel; its uncertainty covers the e mu mu 0.758). GoF setup: resolved 2026-11-30 (`LOG_Result.md`).

## 2026-11-29 (ConvSF of the final production used for the limits, user; AN by an-writer)

- **Decided (user):** "as we measure new ConvSF, let's use the final version for the limit for this round". Supersedes the decision "Keep. Just note that should be installed in the next iteration." (entry below). The ConvSF measured on the final TriLepton production (e mu mu 0.758 +- 0.078, mu mu mu 0.946 +- 0.126) is applied in the SR templates (SignalRegionStudy output tag `HcToWABTagEff_v3`, SRS b322809) and in the CR yields and figures.
- **Inputs checked:** `TriLepton/results/2024/{convsf,cr_summary}.{txt,json}` regenerated 2026-11-29 10:36 by `measConvSF.py` (default tag now `Run1E2Mu_Run3Mu_SRTree_RunSyst_BTagEffHists_HcToWABTagEff`, `measConvSF.py:42`); `SignalRegionStudy/configs/convsf_HcToWA.2024.json` equal to `TriLepton/results/2024/convsf_HcToWA.json` (Central 0.758483 / 0.945628, Total_Up 0.836859 / 1.071243, ratios 1.1033 / 1.1328). The PNGs of `docs/AN-26-267/Figures/BkgEst/2024/{ZGCR,WZCR,ZFakeCR}/` are byte-identical to `TriLepton/plots/AN/2024/ConvSF/`.
- **Numbers changed in the AN (old -> new):** `tab:CRYields` conversion column Z+nonprompt e mu mu 5.5 -> 5.4 (5.454 -> 5.447), WZ e mu mu 24.8 -> 24.7 (24.775 -> 24.745); Z+nonprompt mu mu mu 10.8 (10.793 -> 10.772) and WZ mu mu mu 10.7 (10.679 -> 10.659) unchanged at the quoted precision. Predictions, data/pred and FxFx ratios unchanged (0.987 / 0.997, 0.915 / 0.920). `tab:BkgSRComposition`: conversion 51.36 -> 51.29 / 17.77 -> 17.74, totals 1162.1 -> 1162.0 / 1399.7 -> 1399.6; all printed values unchanged. WZ N_jet ratios, 12% WZ normalization, ZG yields and `tab:CvSF` unchanged. AN `Sections/BkgEst.tex` and `Appendix/BkgEst.tex`: decision sentence, src lines to the 2026-11-29 rerun.
- **Mismatch (outside the AN):** `~/Sync/workspace/SKNanoAnalyzer_Run3/HcToWA_Analyzers/data/2024/ConvSF/convsf_HcToWA.json` still holds the earlier values (0.75938 / 0.94744). No source file of the analyzer reads it (grep), so no result depends on it; resolved 2026-11-29: synced to 0.758 / 0.946 in SKNano be6e21f.

## 2026-11-29 (e e mu conversion region, user)

- **User decision:** measure the conversion SF also in e e mu ("Might measure eemu convsf too?" -> "Yes", after the proposal).
- **Physics:** the ZG definition of e mu mu / mu mu mu applied to e e mu (MET < 40 GeV, 0 b jets, m(ee) off-Z by 10 GeV, |m(e e mu) - mZ| < 10 GeV) selects Z -> e e gamma*, gamma* -> mu mu with one muon lost: it measures the **muon** conversion (the object of the mu mu mu ConvSF), in Z -> e e events. It is a cross-check of the mu mu mu SF and gives the size of the conversion background in e e mu. (The expectation that the ttZ CR conversions are ttgamma electron conversions was not confirmed: 44% / 56%, 2026-11-30.)
- **Implementation:** SKNano `HcToWA_Run3` cb8a1ab (local clone, compile-checked, pushed): region ZG in channel 2E1MU (`TriLepton.h` InChannel, `TriLepton.cc` inReg[kZG] without the SR-channel restriction); the 2E1MU preselection now requires OS electrons with m(ee) > 12 GeV (as the dimuon pairs), the 60 < m(ee) < 120 GeV window moved into inReg[kTTZ] (TTZ content unchanged; 2E1MU cutflow bins 3-4 now count m(ee) > 12). Histograms 2E1MU/ZG/<lane> with the TTZ lanes (Central, DYGVeto, data nonprompt).
- **AN (an-writer):** `tab:TriLepRegions` (e e mu ZG row), `ssec:ZGCR` e e mu paragraph. Measurement done 2026-11-30 (`measEEMu.py`, entries above).

## 2026-11-29 (user decisions: ConvSF kept; ttZ CR as blinded-GoF region, an-writer)

- **ConvSF:** "Keep. Just note that should be installed in the next iteration." Superseded the same day (entry above): the final-production values 0.758 / 0.946 are used for this round.
- **Decided (user), ttZ CR role:** "ttZ region serve as blinded gof region". The ttZ CR (e e mu; SB eemu since 2026-11-30) is the measurement region of the B2G blinded GoF. AN: sentence in the SB subsection with a reference to the GoF paragraph of `ssec:Impacts` (Result). Details in `LOG_Result.md` 2026-11-29 and 2026-11-30.

## 2026-11-28 late night (AN BkgEst: CR numbers from the final TriLepton production, an-writer)

- **Finding:** the CR / SR-composition / ConvSF numbers in `Sections/BkgEst.tex` were from the first (16:26) and V2 (22:16, 2026-11-27) productions, both with the approximate framework b-tag map.
- **Recomputed** with `TriLepton/python/measConvSF.py --tag Run1E2Mu_Run3Mu_SRTree_RunSyst_BTagEffHists_HcToWABTagEff` (final production, 87 files, local copy). Data and nonprompt yields identical; total predictions +0.14 to +0.35%.
  - ConvSF (final production): e mu mu **0.758 +- 0.078** (stat 0.028, nonprompt 0.073, theory 0.003), mu mu mu **0.946 +- 0.126** (0.080 / 0.090 / 0.035); relative 10.3 / 13.3% (lnN 1.1033 / 1.1328, unchanged). Applied in the limits since 2026-11-29. DYG cross-check 0.566 / 0.435 (conv x1.34 / x2.17).
  - Z+fake CR data/pred 0.987 / 0.997 (FxFx 0.913 / 0.921); WZ CR 0.915 / 0.920 (FxFx 0.879 / 0.882); WZ N_jet ratio at >= 2 jets 0.923 +- 0.050 +- 0.080 / 0.933 +- 0.041 +- 0.084; 12% WZ value still covers |1 - r| (+) sigma = 0.122 / 0.115.
  - SR composition: fractions unchanged; prompt 490 / 602 (totals: 2026-11-29 entry).
  - Per-flavour nonprompt lanes now exist (final production): SR e mu mu el +12.5 / -10.4%, mu +10.3 / -9.1%; mu mu mu mu +18.2 / -16.4% (both-flavour +22 / -20%, +18 / -16% unchanged). Closes the per-flavour part of the TODO in `sssec:SystUnc_Fk`.
- **ttZ CR definition re-checked** against SKNano 6b1a017 (`TriLepton.cc` SelectLane is2E1Mu, PassEEMuPlateau, m(ee) 60-120 on pT_corr, inReg[kTTZ], Central lane only, data not blinded): agrees with the AN, including muon pT > 10 GeV (trigger-safe mu > 25 GeV unless an electron > 25 GeV; both electrons > 15 GeV); only the nominal selection is filled (no systematic lanes); the conversion filter applies.
- **AN:** `Sections/BkgEst.tex` (`tab:BkgSRComposition`, prompt composition, `sssec:SystUnc_Fk`, Z+fake and WZ CR paragraphs, `tab:CRYields`, `tab:CvSF`, `tab:WZNjets`, DYG numbers). CR figures and reinstall of the ConvSF: resolved 2026-11-29.
- **Open:** `Appendix/BkgEst.tex` line 8 TODO (no m(ll)/nPV plot script in `MeasFakeRate/python/`, PLAN 3.1).

## 2026-11-28 (ttZ CR as the final validation region, user; AN by an-writer)

- **Decided (user, 2026-11-28):** "We forgot tt+Z control region - it should be noted also in Background estimation section as a final validation region"; "ttZ region do not have to be blinded". Supersedes the 2026-11-27 statement that the ttZ CR of the previous AN is not part of the study. Renamed SB eemu 2026-11-30.
- **Definition** (AN-25-154 `Sections/EventSel.tex:12`, `tab:RegionComparison_ttZ` :72-95, `Sections/BkgEst.tex:4-11`, `ssec:TTZCR` :1093-1100; old `PromptAnalyzer.py:489-490, 596-627`): exactly 2 OS electrons + 1 muon tight, no additional loose lepton; pT(e) > 15 (10) GeV tight (loose), pT(mu) > 10 GeV; EMu triggers with trigger-safe pT; 60 < m(ee) < 120 GeV; N_j >= 2, N_b >= 1; no MET cut. Signal-depleted (A -> ee suppressed by (m_e/m_mu)^2 ~ 2e-5), composition similar to the SR, orthogonal to e mu mu / mu mu mu, not blinded.
- **Implementation checked against the code:** SKNano `HcToWA_Run3` commit 6b1a017: TriLepton channel `2E1MU`, region `TTZ`, flag `Run2E1Mu`; `HcToWABase::PassEEMuPlateau` (mu > 25 and e1, e2 > 15, or (e1 > 25 or e2 > 25) and mu > 10 GeV, raw pT); `SelectLane` is2E1Mu (1 loose muon, exactly 2 veto electrons, both loose with pT > 15); OS electrons and the m(ee) window on pT_corr four-vectors; `inReg[kTTZ]` = N_j >= 2, N_b >= 1; data tight filled (not blinded); nonprompt lanes with both flavours of fake rates; MC weights as e mu mu (EMu trigger SF over all three leptons); histograms only (no SR / Train RNTuple). Agrees with the AN-25-154 definition. The ConvSF is not applied in TriLepton (applied downstream, per channel).
- **AN:** `Sections/BkgEst.tex` section intro, `tab:TriLepRegions` (e e mu column), subsection `ssec:BkgEst_TTZCR` (now `ssec:BkgEst_SBeemu`).
- **Open (still):** user decision, PLAN 3.4 / 3.6: uncertainties of the nonprompt and conversion estimates in the SB test (30% / 20% of AN-25-154, or the 2024 nuisances) and which ConvSF applies to e e mu. Later phase, PLAN 5.3: ParticleNet scores in the SB. Yields and GoF region: done 2026-11-29 / 2026-11-30.

## 2026-11-28 (DY vs DYG overlap)

- **DY 2J vs DYGto2LG overlap**: moved to the next iteration of the analysis (user), together with the eps_p treatment, the prompt subtraction of the fake rates and the DYGto2LG comparison. The SR prediction and the b-tag cross-check use DY 2J without DYGto2LG for now.

## 2026-11-27 (nonprompt nuisances in the templates, user)

- **Decided (user), S5 of `PLAN_Signal.md`:** F1 implemented as decided: per-flavour shape nuisances (muon, electron) from Total_Up / Total_Down of one flavour at a time, shared by e mu mu and mu mu mu; TriLepton gets per-flavour nonprompt weight fields (tree mode) and histogram lanes (per-flavour sizes: 2026-11-28 late night). No per-channel lnN.

## 2026-11-27 (eps_p: deferred to the next iteration, user)

- **Decided (user):** eps_p = 1 is kept for the feasibility study (F4 (a), quantified by the closure: prompt LNT share 1.4% e mu mu, < 0.1% mu mu mu, vs rate uncertainty 7.2% / 11.3%); the prompt-rate treatment goes to the next iteration after the final limits, with the prompt subtraction of the fake rates and the DYGto2LG comparison. AN `sssec:BkgEst_FkPromptRate`: statement and a next-iteration TODO.

## 2026-11-27 (WZ normalization uncertainty: 12%, correlated)

- **Decided (user):** WZ normalization uncertainty 12%, one lnN fully correlated between e mu mu and mu mu mu. It is |1 - r| (+) sigma(r) of the WZ CR ratio at N_jets >= 2, 0.072 (+) 0.095 = 0.12 (e mu mu) and 0.061 (+) 0.093 = 0.11 (mu mu mu), the larger for both. Supersedes the 10% of the entry below (a wrong rounding of the same sum). AN: `Sections/BkgEst.tex`, `Sections/Dataset.tex`. Effect on the expected SR background: 0.8% (e mu mu), 0.9% (mu mu mu).

## 2026-11-27 (AN: background estimation finalized for the feasibility study, an-writer)

- **Written** (`Sections/BkgEst.tex`, `Appendix/BkgEst.tex`) from `TriLepton/results/2024/` (first production 16:26, then V2 22:16): section intro, region table `tab:TriLepRegions`, nonprompt application regions and closure decision, Z+nonprompt CR, conversion subsection (C1-C5, `tab:CvSF`, DYG cross-check deferred), prompt background and WZ CR, appendix CR figures. Numbers moved to the final production on 2026-11-28 late night / 2026-11-29 (entries above); the fractions did not change: expected SR background nonprompt 53 / 56%, ttX 31%, WZ 7 / 8%, conversion 4 / 1%, ZZ 4 / 3%; SR prompt composition ttX 74 / 72%, WZ 16 / 18%, ZZ 9 / 8%, others 2%; SR nonprompt yield change with the Total_Up/Down rates (both flavours together) e mu mu +22 / -20%, mu mu mu +18 / -16%.
- **Findings (still valid):**
  - The WZ N_jet ratio uses a flat 25% of the nonprompt yield as its nonprompt uncertainty (measConvSF.py:287), not the Total_Up/Down lanes (effect 16-26% of the nonprompt yield in the CRs); stated in the AN.
  - The Z+nonprompt CR is dominated by WZ (53-56% of the prediction; nonprompt 30-32%), so it tests the rates with limited purity; its >= 2-jet, MET > 40 GeV events are also in the WZ CR (the regions overlap, as in B2G-25-013).
  - Plots: the ZFake / WZ `trilep_mass` plots are drawn to 150 GeV with the overflow in the last bin, although the configured range is 50-300 GeV; the `nonZLep_eta` of the electron is eta, not eta_SC (`pe[0].Eta()`, `TriLepton.cc:317`), unlike `electrons_1_scEta` (stated in the captions).
  - Resolved later: `Dataset.tex` WZ N_jet sentence and DYGto2LG TODO (`LOG_Dataset.md` 2026-11-27); SystUnc `ssec:ConvSFSyst` / `ssec:WZSyst` (`LOG_SystUnc.md` 2026-11-28); 10% vs 12% WZ (entry above); eps_p (entry above).
- **Open:**
  - next iteration (after the final limits): prompt-subtraction method of the fake rates (closure, PLAN 3.1/3.3); DYGto2LG comparison with an overlap removal on the parent photon (C1 (b), PLAN 3.4).
  - later phase: main simulated nonprompt sources in the SR (needs a nonprompt-MC mode) (PLAN 1, 3.3); nonprompt fraction on/off Z in the mu mu mu SR and composition after ParticleNet (PLAN 5.3, 6.1); ttX split in the SR; shape effect of the nonprompt nuisances (PLAN 3.3, 6.1); correlation with 2022-2023 (PLAN 6.2); WZ in the SR after ParticleNet and the impact of the WZ nuisance (PLAN 3.5, 6.3); prompt-normalization m(ll) / nPV plots (appendix line 8, PLAN 3.1).

## 2026-11-27 (WZ: no N_jet SF in 2024, normalization uncertainty instead)

- **Decided (user):** no WZ N_jet SF in the 2024 feasibility study; WZ (POWHEG, MATRIX NNLO normalization) gets a normalization uncertainty, one lnN shared by e mu mu and mu mu mu, covering the WZ CR comparison at N_jets >= 2 (the SR jet multiplicity): (data - non-WZ) / WZ = 0.928 +- 0.050 (stat) +- 0.080 (nonprompt) (e mu mu), 0.939 +- 0.041 +- 0.084 (mu mu mu) (first production; final production 0.923 / 0.933, 2026-11-28 late night). Size: 10% here, superseded by 12% (entry above). The 1-jet deficit (0.73 / 0.78) is outside the SR. WZ is 7-8% of the expected SR background. Supersedes the B2G Run 3 WZ N_jet SF for this study (PLAN 3.5).

## 2026-11-27 (ConvSF accepted; DYG comparison deferred; WZ CR without the N_jet SF)

- **Decided (user):** "Conversion looks fine": ConvSF e mu mu 0.759 +- 0.078, mu mu mu 0.947 +- 0.126 (first production) accepted (step-3 gate) and installed in `HcToWA_Analyzers/data/2024/ConvSF/`. Values superseded by the final production (0.758 / 0.946, 2026-11-29).
- **Open item, next iteration after the final limits (user):** the comparison with DYGto2LG (C1 (b)), including the fix of the DY overlap removal for internal conversions.
- WZ CR in the SR jet multiplicity: see the entry above (same numbers).

## 2026-11-27 (conversion SF measured; WZ CR first look)

- **Inputs:** first TriLepton production (`SKNanoOutput/TriLepton/Run1E2Mu_Run3Mu/2024/`), `TriLepton/python/measConvSF.py` -> `TriLepton/results/2024/convsf.{txt,json}`, `convsf_HcToWA.json` (correctionlib `ConvSF`), plots `TriLepton/plots/AN/2024/ConvSF/`. SFs superseded by the final production (2026-11-28 late night); data and nonprompt yields unchanged there.
- **Result (ZG CR, nominal C1 (a): DY 2J + TTG), first production:**

  | | data | nonprompt | conversion MC | ZZ | WZ | ttX + others | SF | stat | nonprompt | theory | total |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | e mu mu | 2783 | 726.9 | 2449.6 +- 53.1 | 166.6 | 24.5 | 4.7 | 0.759 | 0.028 | 0.073 | 0.003 | 0.078 (10.3%) |
  | mu mu mu | 1504 | 397.1 | 611.5 +- 26.4 | 485.6 | 37.2 | 4.7 | 0.947 | 0.080 | 0.090 | 0.035 | 0.126 (13.3%) |

  Within the B2G ranges (e mu mu 0.51-0.75, mu mu mu 0.53-1.13 per era). The nonprompt component (fake-rate Total variation, about +-25% of the nonprompt yield) dominates; theory is small (mu mu mu: ZZ 4.2%).
- **Cross-check C1 (b) does not hold as built:** DYGto2LG + TTG + DY 2J (DYGVeto) gives SF 0.567 (e mu mu) and 0.436 (mu mu mu): the conversion prediction is 34% (e mu mu) and 2.2x (mu mu mu) larger than with DY 2J. Likely cause: the DY overlap removal vetoes only DY events with a prompt status-1 photon (pT > 10 GeV, dR > 0.1), but DY internal conversions (gamma* -> l l in the shower) have no final-state photon, so they are kept in DY while DYGto2LG also contains them (type 5): double counting, strongest in mu mu mu (internal conversions only). A fix needs the veto on the parent photon of the conversion pair (analyzer change and rerun of DY 2J): deferred to the next iteration.
- **WZ CR (after the ConvSF, POWHEG WZ, no WZ N_jet SF), first production:** data / prediction 0.916 (e mu mu: 3366 vs 3673) and 0.922 (mu mu mu: 5243 vs 5688) (final production 0.915 / 0.920); WZ 69% of the prediction, nonprompt 20-23% (its Total_Up shift +188 / +232 events, about 5% of the prediction). Data / prediction falls with MET (about 1.0 at 40-60 GeV, 0.8 above 120 GeV) and with the electron pT (e mu mu). (data - non-WZ) / WZ (POWHEG) by N_jets: e mu mu 0.98 (0 jets), 0.73 (1), 0.80 (2), 1.22 (>= 3); mu mu mu 0.94, 0.78, 0.90, 1.02: the 1-jet bin is low in both channels, so the N_jet dependence that motivated the B2G WZ N_jet SF is still there in 2024.
- **Z+fake CR (>= 2 jets, 0 b, on-Z):** first production 0.990 / 1.001 (final production 0.987 / 0.997).

## 2026-11-27 (TriLepton analyzer: step 1 of PLAN_ConvSF)

- **Code** (C++, `HcToWA_Analyzers`, SKNano `HcToWA_Run3` from 957557e; the local copy `TriLepton/analyzer/` (removed 2026-11-30; git history 806436c)):
  - `GenLeptonType.{h,cc}`: port of the B2G-25-013 lepton truth classification (old `AnalyzerCore.cc` GetLeptonType and helpers) to GenView. Two deviations from the old code, its intent: absolute PDG ids in IsFromHadron (the old signed comparison missed W-, anti-top, positive leptons and negative hadrons in the ancestry walk) and |dphi| in the same-supercluster search (old: signed DeltaPhi).
  - `TriLepton.{h,cc}`: SR (>= 2 jets, >= 1 b), ZFake (>= 2 jets, 0 b, on-Z), ZG and WZ CRs (B2G selections, C3) for e mu mu and mu mu mu; MC tight events with the C5 weights; data tight events in the CRs only (**SR blinded**: no histogram and no preselection cutflow bin for tight data events); data loose-not-tight events with the fake weight (Central, Total_Up, Total_Down) in all regions; conversion filter with the veto (C2) for DY 2J, DYGto2LG, TTG; TTG / DYG photon-pT stitching on the leading LHE photon (C1); DYGVeto lane for DY 2J; truth histograms.
- **Test findings** (condor, 3 files per sample, `hcto_prod/trilep_test.sh`):
  - Lepton types in the ZG CR of the conversion samples: 2/3 type 1 and 1/3 conversion types, as expected. Electrons of types -5/-6 all have `Electron_genPartFlav` 22, internal conversions (4) mostly genPartFlav 1 (NanoAOD counts them prompt): the classifier agrees with NanoAOD where it can.
  - Type 0 (GenPart pruning) negligible: < 0.5% of the events in WZ / ZZ.
  - Conversion filter (after the pair cuts, DYto2Mu 2J MLL50, 3 files): 68% kept in e mu mu, 22% in mu mu mu.
  - DYGto2LG LHE cuts: photon pT > 10 GeV (1.4% of the events below, LHE level), dR(gamma, l) > 0.1, no |eta| cut; the PTG100 sample starts at LHE pT = 100 GeV, so the stitching on the LHE photon matches the sample definition. The DY overlap removal uses the same cuts on the leading prompt status-1 generator photon.
  - **Correction of the C1 statement** ("for mu mu mu, (b) changes nothing"): DYGto2LG does populate the mu mu mu ZG CR, through type 5 (gamma* -> mu mu from the matrix-element photon in the shower), 1/3 of its leptons there.
  - Prompt MC: WZ and ZZ events >= 99% all-prompt in every region; TTG populates the SR (b jets), hardly the ZG CR.
- **Production** `hcto_prod/submit_trilep.sh` (14:14): all Skim_TriLep data (MuonEG, Muon0, Muon1) and the 63 MC skims, flags Run1E2Mu, Run3Mu -> `SKNanoOutput/TriLepton/Run1E2Mu_Run3Mu/2024/`. Post-processing `TriLepton/python/measConvSF.py`.
- Leftovers seen in `/pnfs` (not touched): `SKNanoSkim/2024/{MC,DATA}/Skim/choij/Skim_TriLep_StageOutTest_*`, and an empty `SKNanoOutput/TriLepton/Run1E2Mu_Run3Mu_TriTest/2024/`.

## 2026-11-27 (conversion SF: C1-C6 decided)

- **C6 (user): (a)**, one C++ TriLepton analyzer for SR, ZG CR, WZ CR ("no reason to use python"); **SR data blinded throughout the feasibility study** (rule added to `CLAUDE.md`).
- **C5 (user): the DiLepton weights** (PU, electron reco SF, our ID SFs, T1 trigger SF, b-tag 1a); no top pT, no muon reco SF (MUO 2024: ~1, only for high-precision analyses, not in the 2024 jsonpog), no WZ N_jet SF. ZG CR theory for ZZ: MATRIX nNNLO scale (+) PDF 4.2% (user; B2G 6.4%).
- **C4 (user): stat (+) nonprompt (Total_Up/Down rates) (+) theory, larger of up/down per component**, one lnN per channel, channels uncorrelated. Theory from the B2G Run 3 xsecErr with the 50% fallback, but WZ takes its theory uncertainty, not 50% (user; B2G Run 3 fell back to 50% for WZ because `KFactors.json` has no WZTo3LNu_powheg entry, `measConvSF.py:60-70`): MATRIX NNLO QCD scale (+) PDF, weighted over the channels of our cross section = 1.6%. (WZ N_jet SF: decided not used, entries above.)
- **C3 (user): the B2G ZG CR selection unchanged** (`PromptAnalyzer.py:684-772`: 3 tight leptons, no extra loose, MET < 40 GeV PUPPI Type-I, N_b = 0, off-Z pair(s), |m(3l) - 91.2| < 10 GeV, trigger-safe cuts), on the 2024 objects; no extra N_jet diagnostics ("conversion background is a small portion of the background").
- **C2 (user): GetLeptonType port with a veto**: >= 1 tight lepton of a conversion type (4, 5, -5, -6) and no other lepton of hadronic origin or unmatched (types -1 to -4), in SR and CR, for all conversion samples; prompt MC unfiltered. Differs from the B2G code (no veto) and follows the B2G AN text.
- **C1 (user): (c)**, DY 2J + TTG nominal (as B2G), DYGto2LG + TTG with a DY overlap removal as the cross-check of the SF. TTG stitched on the generator photon pT (inclusive < 100, PTG100 100-200, PTG200 > 200 GeV). Details in `docs/PLAN_ConvSF.md` C1.

## 2026-11-27 (closure: e mu mu result kept for the feasibility study, user)

- **Decision (user):** the e mu mu yield test fails at the margin (1.084 +- 0.079, 1.07 sigma; shape test passes), so the closure is kept as it is for the feasibility study; no method revision now. The prompt subtraction method is an open item for the next revision round, after the full limit calculation ("estimate prompt subtraction method as open item"). This supersedes the plan rule "a failure leads to a method revision" for this round. In the AN since the 2026-11-27 BkgEst pass.

## 2026-11-27 (MC closure in tt: mu mu mu passes, e mu mu fails the yield test)

- **Analyzer** `ClosFakeRate` (C++, `HcToWA_Analyzers`, new; SKNano `HcToWA_Run3` from 957557e; the local copy `MeasFakeRate/analyzer/` (removed 2026-11-30; git history 806436c)): B2G-25-013 ClosFakeRate/MatrixAnalyzer selections on the HcToWABase objects (e mu mu: 2 loose muons + 1 loose electron (veto 10 GeV), EMu paths, trigger-safe cuts, pT_corr scaling, OS muons m > 12 GeV; mu mu mu: 3 loose muons, DblMu path, 20/10/10 GeV, |sum q| = 1, both OS pairs > 12 GeV; >= 2 jets, >= 1 UParT medium b jet); SR = all tight, SB = >= 1 loose-not-tight with w = -prod(-f/(1-f)) for each rate set of `fakerate_HcToWA.json` (installed in `HcToWA_Analyzers/data/2024/FakeRate/`); MC weight MCweight x lumi x PU (MCweight() = sign(genWeight) x xsec / sumSign, `AnalyzerCoreWeights.cc:297`); generator splits for F4. Production `hcto_prod/submit_closfr.sh` (11:27, 13 jobs) -> `SKNanoOutput/ClosFakeRate/Run1E2Mu_Run3Mu/2024/`. Evaluation `MeasFakeRate/python/evalClosure.py` -> `MeasFakeRate/results/2024/closure.{txt,json}`, plots `MeasFakeRate/plots/AN/2024/Closure/`.
- **Result (F3, QCD-MC rates; TTLL + TTLJ powheg):**

  | | N_obs | N_pred | (A) ratio | (B) chi2 / ndf, p | verdict |
  |---|---|---|---|---|---|
  | e mu mu, m(mumu) | 574.0 +- 3.6 | 529.4 +- 2.4 | 1.084 +- 0.079 (FAIL, 1.07 sigma) | 57.7 / 47, 0.14 (PASS) | **FAIL** |
  | mu mu mu, m_low | 409.2 +- 3.0 | 427.7 +- 2.3 | 0.957 +- 0.109 (PASS) | 23.7 / 40, 0.98 (PASS) | |
  | mu mu mu, m_high | | | (same) | 64.8 / 71, 0.69 (PASS) | **PASS** |

  Rate uncertainty in the prediction (data-rate groups): e mu mu 7.2% (stat 4.6, PromptNorm 0.3, AwayJet 5.5, BTag 0.8%), mu mu mu 11.3% (3.9, 2.2, 7.5, 7.3%). The (A) deviation is (1.08436 - 1) / 0.07872 = 1.07 sigma (1.06 from the rounded values).
- **Diagnostics:** obs / pred with the data rates: e mu mu 0.968, mu mu mu 0.831; with the tt-MC rates: 1.142, 1.056. Prompt loose-not-tight share of the prediction (F4, eps_p = 1): 1.4% (e mu mu), < 0.1% (mu mu mu). Observed events with all leptons prompt (genPartFlav 1 or 15): 5.3% (e mu mu), 3.5% (mu mu mu); the method does not predict them by construction, as F3 defines it. On-Z / off-Z (mu mu mu): 0.957 +- 0.118 / 0.957 +- 0.106, both shape tests pass. e mu mu: the excess grows with m(mumu): summed ratio 1.25 above 120 GeV (1.06 below), single 4 GeV bins 1.03-1.40; 17% of the observed e mu mu events lie above 120 GeV.
- **Plots:** the non-mass closure plots carry a statistical band only; merged-bin plots show "Events / bin" (not divided by width); the m(mumu) plots' last bin holds the overflow (196-inf for e mu mu).
- **AN (an-writer):** `sssec:BkgEst_FkClosure` (`tab:FRClosure`, `tab:FRClosureDiag`, `fig:FRClosureMass`), `sssec:BkgEst_FkPromptRate`, `Appendix/BkgEst.tex` `appendix:FakeClosure`. The e mu mu failure: decided in the entry above.

## 2026-11-27 (conversion SF: survey of B2G-25-013, plan)

- **Survey** (AN-25-154, B2G-25-013, V3 TriLepton, SKNanoAnalyzer PromptAnalyzer/MatrixAnalyzer/AnalyzerCore): summarized with file:line in `docs/PLAN_ConvSF.md` section 1. Three mismatches between the old note and code found (CR filter only for DYJets/TTG; no veto on non-conversion leptons despite the AN text; only the up shift used for the nonprompt and theory components).
- **Plan** `docs/PLAN_ConvSF.md`; decisions C1-C6 taken the same day (entry above).

## 2026-11-27 (AN: fake-rate part finalized, an-writer)

- **Written** (`Sections/BkgEst.tex` nonprompt subsection, `Appendix/BkgEst.tex` `appendix:HLTNorm`, `appendix:FakeRatePlots`) from the final results `MeasFakeRate/results/2024/{mu,el}/` (run_rates.sh, 10:59-11:00, after the tt rerun) and `fakerate_HcToWA.json`: F1-F4, fit-based prompt scale (`tab:FRPromptScale`), rates (`tab:FRRatesMu`, `tab:FRRatesEl`, `fig:FakeRateMu`, `fig:FakeRateEl`). As implemented: path per pT_corr bin (`measFakeRate.py:74-75`); no negative or undefined data bin; pT_corr > 200 GeV takes the last bin (flow clamp); rates clipped to [0, 0.95].
- **Numbers recomputed from the final files** that replace those of the entries below (written before the tt rerun or rounded): muon QCD MC / data below 30 GeV 0.91-1.07 (was: within ~5%); tt / QCD muons below 50 GeV 0.86-1.03, b 0.80-1.00 (was: 0.86-0.97, 0.80-0.96); muon loose chi2/ndf with s = s_Z 50-55 (was 39-55: 39.6 is the bounded fit); muon 100-200 GeV total 24-31% (was 24-30%); Ele8 tight sideband data / (s MC) 0.81 (was: data above by 0-20%); post-fit muon MT (bounded plots): 0.85-0.97 at 30-60 GeV, up to 1.24 at the Jacobian peak (Mu8 loose), 0.83-0.95 above 115 GeV (was: 0.85-0.9 and 0.8-0.85).
- **Muon high-pT rise:** the 100-200 GeV rates exceed the 50-100 GeV ones by 1.3-1.8 times the combined bin-by-bin total uncertainty (not within 1 sigma); QCD MC 0.07-0.14 there. Written factually.
- **Script / plot inconsistencies:** the free-fit files are `promptfit_MT.*` (no `_free` suffix); `promptfit_MET.*` (09:53) predate the tt rerun and are not regenerated by `run_rates.sh`. Plots: in the PromptFit plots the k_QCD caption overlaps the legend; in `map_<fl>` the y-axis title is clipped. (Docstrings fixed, JSON installed: later entries.)
- **Open:** later phase: Z-window m(ll) and nPV plots (no plot script yet, PLAN 3.1); nuisance correlation for a combination (PLAN 6.2). (Per-path PU, eps_p, closure, Z+nonprompt CR: decided or done in the entries above.)

## 2026-11-27 (F2 decided; no top pT weight; MT/MET shape closed)

- **Decided (user), F2:** in the feasibility study no transfer correction (no flavour-based rates); the measured data rates are used with the bin-by-bin uncertainty, which covers the source dependence through the b-tag and away-jet variations.
- **Decided (user): no top pT reweighting in the search analysis.** `MeasFakeRate.cc` applied `TopPtWeight()` to tt powheg in the nominal MC weight (an-writer finding); removed, rebuilt (previous version (removed 2026-11-30; git history 806436c)). The old TTLL/TTLJ outputs in `SKNanoOutput/MeasFakeRate/MeasMuFR_MeasElFR/2024/` (2 files + provenance) were removed over xrootd (user permission, `hcto_prod/skim_debug/removed_2026-11-27_measfr_tt.txt`) and tt rerun into the same directory (`hcto_prod/submit_measfr_tt.sh`, 10:17, run `2026_11_27_101634_MeasFakeRate_MeasMuFR_MeasElFR`, 243 jobs; effect < 0.7%). The other 20 prompt-MC samples are unchanged (`TopPtWeight()` = 1 for them).
- **Decided (user), F3:** closure criterion = (A) yield test and (B) shape test, both required per channel, with the QCD-MC rates; on-Z / off-Z, the generator-matched split and the data-rate prediction as diagnostics (PLAN_BkgEst F3). Fixed before the closure was run.
- **Decided (user), F1:** a single shape nuisance per lepton flavour (`CMS_..._nonprompt_mu/_el`), up/down templates from the rates central +- the bin-by-bin total, coherent over bins and shared by the channels (B2G-25-013: lnN per era and channel). JSON syst `Total_Up` / `Total_Down` added (`makeFakeRateJson.py`, from `plotFakeRate.total_unc`).
- **Decided (user), F4:** option (a): eps_p = 1, **quantified by the closure only** (generator-matched split of the prediction); no tag-and-probe measurement of the prompt loose-to-tight efficiency in the feasibility study.
- **Corrected numbers:** see the AN entry above. Docstrings of measFakeRate.py, fitPromptScale.py, makeFakeRateJson.py updated (no top pT; fit modes; F1).
- **Decided (user): no per-path pileup reweighting** for the prescaled paths (nPV 2.4-4.4% higher in data in the Z region, alike for all paths; rates bin by bin).
- **Closed (user):** muon MT shape and MET modelling are not pursued for the fake rates, since the rates are measured bin by bin (they affect only the prompt-scale fit quality, whose deviation from the Z-window scale is the PromptNorm uncertainty).

## 2026-11-27 (rates script, step-2 gate, first rates; W region contaminated)

- **Script** `MeasFakeRate/python/measFakeRate.py` (`--step gate|rates`; results `MeasFakeRate/results/2024/{mu,el}/{gate,rates}.{txt,json}`): prompt scale s per (path, ID) = data / (all 22 prompt-MC samples, all classes) in the OS Z window (bins 76-106 GeV); delta per (path, flavour) from the tight lepton = (a) Z stat (+) (b) W-region |data/(s MC) - 1| (+) (c) lanes on R = QCD region / Z window (JES, JER, unclustered, lepton scale/resolution; pileup reported, not included) (delta replaced by the fit-based definition below). Rates rebinned to the F7 grid, one path per pT_corr bin (V4 mapping: mu Mu8 < 30 GeV, Mu17 above; e Ele8 < 20, Ele12 20-35, Ele23 above), variations Away20/30/60, BTag, PromptNorm; QCD and tt MC rates per class. Plots `MeasFakeRate/python/plotWRegion.py` -> `MeasFakeRate/plots/AN/2024/WRegion/`.
- **Gate:** s (tight) Mu8 1.58e-4, Mu17 2.76e-3, Ele8 1.07e-4, Ele12 6.10e-4, Ele23 5.19e-4 (Z stat 0.6-3.9%); objects (c) 3.3-5.0%; nPV mean in the Z region data 36.3-37.2 vs MC 35.4-35.6. Same-sign and sideband checks: corrected values in the AN entry above.
- **Finding: the W region (MT > 60 GeV only) is not prompt-pure.** Tight data / (s prompt MC): Mu8 1.20, Mu17 1.13, electrons ~1.8 (loose 1.4-3.8), concentrated at low MET (Mu17 1.31 at MET < 25 GeV, electrons 2.7) and ~1 above MET 80 GeV (0.92-1.08); QCD MC (same s) is 5-35% of the data there. With QCD MC in the prediction, muon MT agrees within ~5% below 100 GeV, but MET still shows a tilt (data/pred 1.2-1.3 below 30 GeV, ~0.8 above 100 GeV), electrons also an overall excess of ~15-20%. So (b) as defined measures contamination (delta 0.13/0.20 mu, 0.76-0.82 e).
- **First rates (Central, Z-window scale, before the tt rerun; final rates in `MeasFakeRate/results/2024/`):** muons 0.53-0.56 (10-12 GeV) to 0.14-0.23 (30-50 GeV); above 50 GeV the data rate rises (0.16-0.26, 0.35-0.60 at 100-200 GeV) where 70-80% of the tight sample is subtracted prompt MC. Electrons 0.27-0.38 (15-17 GeV), ~0.19 (20-35 GeV), rising above 35 GeV (known isolation feature). No bin negative. Data vs QCD MC and tt / QCD ratios: corrected values in the AN entry above.
- **Proposal (user): prompt scale from a template fit** in the inclusive single-lepton region (no MT/MET cut), checked in the Z window. `MeasFakeRate/python/fitPromptScale.py` (RooFit, extended binned ML, RooHistPdf templates prompt MC and QCD MC; results `results/2024/<fl>/promptfit_{MT,MET}.{txt,json}`, plots `plots/AN/2024/PromptFit/`).
  - MT, tight: s_fit / s_Z = 0.954 (Mu8), 0.991 (Mu17), 1.066 / 1.077 / 1.067 (Ele8/12/23); fit stat 0.2-1.6%; Z check data / (s_fit MC) = 1.048 +- 0.026, 1.009 +- 0.006, 0.938 +- 0.036, 0.928 +- 0.015, 0.937 +- 0.016. chi2/ndf poor for muons (849/58, 1566/58: MT shape around the Jacobian edge and above 110 GeV), fine for electrons (114-312/58).
  - MT, loose: prompt is ~10% of the sample, the free fit lowers s (Z check 1.33, 1.18, 1.37, 1.10, 0.95): not usable alone. MET: fails (prompt yield -> 0 for loose; Z check 1.6-4.8 for tight): MET does not separate prompt and QCD here. k_QCD / s_fit = 1.1-1.3: the QCD MC normalization is roughly right.
- **Fit-quality check (user):** (1) prompt scale fixed to s_Z, QCD free; (2) prompt scale bounded to s_Z (1 +- 0.3), QCD free (`fitPromptScale.py --mode zfixed|zbound`; results `promptfit_MT_{zfixed,zbound}`; plots `PromptFit/{zfixed,zbound}/`). chi2 with the template statistics in the variance.
  - No bounded fit reaches the bound (closest: Mu8 loose 0.753, Ele8 loose 0.731); the bounded fit equals the free fit.
  - Electrons: with s = s_Z, chi2/ndf (with MC stat) 1.1-1.5 tight, 1.2-2.3 loose; bounded 0.9-1.1 tight. The Z scale describes the MT distribution; the QCD MC statistics dominate the variance (chi2 without MC stat 126-399/59).
  - Muons: chi2/ndf 11-18 tight with s = s_Z (loose: corrected value in the AN entry above), hardly better when s floats (tight 11.2, 17.7; s moves by 1-5%). The misfit is in the shape (QCD-dominated MT 30-70 GeV and the MT tail above 110 GeV; post-fit ratios in the AN entry above), not the prompt normalization.
- **Decided (user): prompt scale = the bounded MT fit** (s within s_Z (1 +- 0.3)), per (path, ID), loose and tight; **uncertainty delta = |s_fit / s_Z - 1|** per (path, ID) (PromptNorm variation, coherent over IDs). Reason (user): in the loose sample QCD dominates, so the loose scale propagates little to the rate. Implemented `measFakeRate.py --scale fit` (default; `--scale zwindow` keeps the Z-window version, `rates_zwindow.*`); selection variations use s_fit x s_Z(sel) / s_Z(Nom). Scales relative to s_Z: Mu8 0.753 / 0.954 (loose / tight), Mu17 0.847 / 0.991, Ele8 0.731 / 1.066, Ele12 0.911 / 1.077, Ele23 1.050 / 1.067.
  - Effect on the data rates vs the Z-window scale: < 0.2% below 30 GeV (mu) and < 1% below 25 GeV (e), where the prompt fraction of the loose sample is <= 2%. Muons (Mu17): -1% (30-50 GeV), -5 to -7% (50-100), -18% (100-200); PromptNorm uncertainty 0.6-1.1%, 4-6%, 17-18% there. Electrons: up to -6% (barrel, > 50 GeV), PromptNorm up to 8%.
  - The high-pT muon rise remains (100-200 GeV: 0.29-0.49 vs QCD MC 0.07-0.14): not explained by the prompt normalization.
- **Decided (user): a bin-by-bin rate uncertainty is acceptable**, also where it is large (high pT_corr): the nonprompt leptons of the signal region are dominated by soft leptons.
- **Plots and JSON:** `MeasFakeRate/python/plotFakeRate.py` -> `MeasFakeRate/plots/AN/2024/FakeRate/` (rates, variations, flavour, maps, overviews), per-bin breakdown `results/2024/<fl>/rates_total.txt`. `makeFakeRateJson.py` -> `MeasFakeRate/results/2024/fakerate_HcToWA.json` (FakeRate_Muon, FakeRate_Electron; syst Central, Stat, PromptNorm, AwayJet (60 / 20 mu, 30 e GeV), BTag, MC_QCD, MC_TT and per class; flow clamp, rates clipped to [0, 0.95]).
  - Total per bin (stat, PromptNorm, AwayJet, BTag in quadrature): muons 7-14% below 30 GeV (away-jet pT dominates), 8-20% at 30-50, 25-43% at 50-100 (b tag), 24-31% at 100-200 (stat, PromptNorm; value of the AN entry above); electrons 5-36%, the b-tag variation dominating in most bins (up to 36%).
  - Data vs MC: electrons below 20 GeV the QCD MC is 20-50% above the data (muons: AN entry above).

## 2026-11-27 (AN: nonprompt subsection drafted, an-writer)

- First draft of the nonprompt subsection and appendix skeletons; content superseded by the 2026-11-27 "fake-rate part finalized" entry. Resolved since: top pT weight (F2 entry), F1-F4, pTcorr range per path.
- **Mismatches still valid:**
  - The prompt-MC lanes include pileup up/down (`MeasFakeRate.h:51-55`), not listed in F5 (c) (JES, JER, unclustered, lepton scales). Written in the AN as implemented.
  - PLAN section 1 says QCD Mu/EM/bcToE "13 pT bins each"; the samples used are 12 per filter (`submit_measfr.sh`, `tab:QCDSampleList`).
  - PLAN section 1 table, binning row, tags the electron 1.444/1.479 question as F2; it was decided as F7.
  - Header comment of `MeasFakeRate.h:17-19` dates the no-matching decision "user, 2026-11-25"; this log has it on 2026-11-26.
  - The Ele8 offline cut (10 GeV) is superseded by the single-electron pT > 15 GeV requirement (`MeasFakeRate.cc:311`); same as V4's electron pTcorr bins starting at 15, but AN-25-154 `tab:trigger_pt_cuts` lists Ele8 as pT > 10, pTcorr > 10.

## 2026-11-27 (measurement production submitted, PLAN step 2)

- `hcto_prod/submit_measfr.sh` (08:03), `MeasFakeRate`, flags per input (each output holds only the flavour it measures):
  - `MeasMuFR` (`SKNanoRunlog/2026_11_27_080239_MeasFakeRate_MeasMuFR`, 54 jobs): Skim_FakeRate Muon0, Muon1 and the 12 MuEnriched QCD skims;
  - `MeasElFR` (`2026_11_27_080248_MeasFakeRate_MeasElFR`, 62 jobs): Skim_FakeRate EGamma0, EGamma1 and the EMEnriched + bcToE QCD skims (F8);
  - `MeasMuFR,MeasElFR` (`2026_11_27_080258_MeasFakeRate_MeasMuFR_MeasElFR`, 855 jobs): prompt MC unskimmed (F6), the 22 DiLepton samples (DY 2J per flavour MLL 10-50 and 50-inf, TTLL/TTLJ powheg, single top t/tW/s lep, WW/WZ/ZZ pythia, W 2J per flavour); systematic lanes for the Z-region normalization.
- **Done 2026-11-27 09:03:** all status 0; 90 output files (MeasMuFR 28 = 16 data periods + 12 MuEnriched; MeasElFR 40 = 16 + 24 EM/bcToE; prompt 22) in `/pnfs/.../SKNanoOutput/MeasFakeRate/<flags>/2024/`, synced locally. Empty test directories `MeasMuFR_MeasElFR_FRTest*` from 2026-11-25/26 are still there (nothing deleted).

## 2026-11-27 (F7 binning decided; F8: QCD EM and bcToE samples are disjoint)

- **Decided (user), F7:** the proposed bins: muons pTcorr {10,12,14,17,20,30,50,100,200} x |eta| {0,0.9,1.6,2.4}; electrons pTcorr {15,17,20,25,35,50,100,200} x |eta_SC| {0,0.8,1.444,2.5} (ID barrel/endcap boundary instead of V4's 1.479; `MeasFakeRate` fills finer |eta| edges including both, `kEtaEdges` in `src/MeasFakeRate.cc`, so the choice is made when the rates are built). **No merging of the highest-pT bins**: a pT bin whose rate goes negative after the prompt subtraction takes the rate of the previous (lower) pT bin of the same |eta| row (user 2026-11-27).
- **Found, F8:** in RunIII2024Summer24 the EMEnriched and bcToE QCD samples are disjoint by construction. GEN fragments from McM (public API; GS requests GEN-RunIII2024Summer24GS-00024..00034, 00052 for EMEnriched and 00002..00012, 00051 for bcToE; all 12 pT-hat bins 15-20 ... 1000-inf, same pT-hat ranges in both):
  - bcToE: `generator * genParticlesForFilter * bctoefilter` (BCToEFilter: electron from b/c hadron, ET > 5 GeV, |eta| < 3.05);
  - EMEnriched: `generator * (genParticlesForFilter + ~bctoefilter + emenriched)`: the same BCToEFilter, inverted, then EMEnrichingFilter (isolated EM deposit, ET > 20 GeV).
  The two samples add up (each weighted by its own cross section x filter efficiency) without double counting: their union is the QCD phase space passing bcToE or (EM-enriched and not bcToE). The McM `notes` of these requests ("muon preselection") are copied boilerplate, not the filter. Combination as in V4 is valid. **Decided (user), F8:** electrons EMEnriched + bcToE (added with their cross sections), muons MuEnriched only.

## 2026-11-26 (no trigger matching in the fake-rate measurement)

- **Decided (user):** for consistency between the flavours, no trigger-object matching for muons or electrons (follows the finding of 2026-11-25 that the muon legs have no trigger object in NanoAODv15). Supersedes the matching part of F5 and F9: no trigger matching anywhere in the analysis. The measured lepton (single) or the leading lepton (Z region) is above the path's offline pT cut, as V4.
- **Code:** all matching removed from `MeasFakeRate` (leg bits, `Matched`, `QCDUnmatched`, `Diag/match`, `Diag/toBits`, trigger-object read). Condor test (Muon0, EGamma0, TTLL): TTLL prompt T/L 0.90-0.93 for all five paths.

## 2026-11-25 (implementation tests; muons not trigger matched; skim data and QCD only)

- **Implemented** in `HcToWA_Analyzers` (backups (removed 2026-11-30; git history 806436c)): `MeasFakeRate` (flags `MeasMuFR`, `MeasElFR`) and `Skim_FakeRate`. ~7k events/s per job.
- **Muon leg bit (user asked whether it is right): there is none.** NanoAODv15 stores a muon trigger object only if it passes one of its quality bits (`skipObjectsNotPassingQualityBits = True`, `PhysicsTools/NanoAOD/python/triggerObjects_cff.py`, CMSSW_15_0_19). The last filters of the paths (2024 menu, CMSSW_14_0_19 `HLT_FULL_cff.py`) are `hltL3fL1sMu5L1f0L2f5L3Filtered8TkIsoVVLFiltered` (Mu8) and `hltL3fL1sMu1lqL1f0L2f10L3Filtered17TkIsoVVLFiltered` (Mu17); bit 0 "TrkIsoVVL" needs `*RelTrkIsoVVLFiltered0p4` or `*RelTrkIsoVVLFiltered` (dimuon paths), and no other bit covers them. A muon that fired only Mu8/Mu17 therefore has no trigger object; the "any L3 object above the online pT" match of the first version succeeded only for muons that also passed another filter (bits 1 Iso, 3 1mu, 5 1mu-1e dominate in Muon0, i.e. mostly IsoMu24). This explains the tests: match efficiency in Muon0 0.19 (Mu8) and 0.78 (Mu17), QCD Mu 0.35 (Mu8), and the tight-to-loose ratio matched vs unmatched 0.40 vs 0.13 (data Mu17), 0.71 vs 0.27 (QCD Mu, Mu8): the match selected isolated muons and would bias the rates.
- **Changed:** muon paths not trigger matched, electrons kept bit 0 (match efficiency 0.97-1.0); superseded 2026-11-26 (no matching for either flavour). SKNano reads no L1 muons, so an L1 match is not available.
- **Other test results:** TT sanity: prompt T/L 0.80-0.96; nonprompt b muons 0.36 (10-15 GeV) to 0.02 (> 50 GeV). Skim efficiency (2 files): Muon0 1.7%, EGamma0 0.87%, QCD Mu 20-30 16%, TTLL 83%.
- **Decided (user):** skim only data and QCD MC; the prompt MC (TT, DY, W, ST, VV) runs on the unskimmed samples (the skim keeps ~80% of them, no gain). Updates F6.

## 2026-11-25 (F6: skim)

- **Decided (user):** skim the fake-rate inputs (`Skim_FakeRate`: one prescaled fake-rate path fired, >= 1 loose lepton) to /pnfs SKNanoSkim; the measurement runs on the skims. Restricted to data and QCD MC later the same day (entry above).

## 2026-11-25 (F9: trigger matching)

- Superseded by 2026-11-26 (no trigger matching anywhere). The proposal of event-level matching for the analysis selections was not taken. Also recorded in `LOG_Trigger.md`.

## 2026-11-25 (F5: prompt normalization)

- **Decided (user):** prompt scale per (path, ID) normalized to the Z region; **no 15% floor**. Details in PLAN_BkgEst F5. The uncertainty definition (Z stat (+) W-region transfer (+) object systematics) was replaced on 2026-11-27 by the bounded MT fit and delta = |s_fit / s_Z - 1|; the trigger matching by 2026-11-26 (none).

## 2026-11-25 (plan for fake rates and closure)

- **Scope (user):** this round covers the fake-rate measurement and the closure test only (PLAN 3.1-3.3); conversions, WZ and normalization uncertainties later, since they depend on the lepton and trigger SFs and the trilepton skims. Plan: `docs/PLAN_BkgEst.md`, decisions F1-F9 (all taken by 2026-11-27).
- **StatComm comment (user pointed to it):** `~/Sync/Documents/Paper/B2G-25-013/Reviews/CWR/forNextIteration.md` item 7, from R07-010 (`comments/COMMENTS_08_SYSTUNC.md:38`): a closure test is pass/fail, the non-closure must not be the systematic uncertainty. B2G-25-013 kept the chi2-scan lnN (10-40%; option A, short reply). Related: item 8 (eps_p = 1, Greg R06-013), item 6 (electron `dr03TkSumPt` only above 35 GeV; kept as is, user 2026-11-24). Also Section 8 referee items 2 and 8 (rate-measurement uncertainty not propagated; revoked past the PAS stage).
- **Survey of the old code** (`docs/previous_analysis/`):
  - MeasFakeRateV4 is the final version (V3 `CLAUDE.md:32`); V1-V3 legacy.
  - Triggers and pT^corr ranges per AN-25-154 `tab:trigger_pt_cuts`; one trigger per pT^corr bin (`measFakeRate.py:196-206`).
  - Prescales: none used; MC x full luminosity, scaled per (trigger, ID) to the data Z yield (`MeasFakeRateV4.cc:315-320`, `measFakeRate.py:71-145`; `prompt_scale.json`). `PromptNorm.csv` is a summary not read by code.
  - Variations PromptNorm +-15% (hard-coded), away-jet pT 60 / 20 (mu) / 30 (e) GeV, RequireHeavyTag were computed, but `convertLeptonFakeRateToJson.py:160` keeps only the central data rate; the fit used only the closure lnN (`Common/Data/FakeNorm.json`). Converter pT capped at 100 GeV; `MyCorrection.cc:433` clamps Run 3 muon pT^corr at 49 GeV.
  - No prompt rate anywhere (`TriLeptonBase.cc:75-107`, `MatrixAnalyzer.py:421-440`).
  - Closure: `ClosFakeRate` on TTLL powheg skims, no gen matching; QCD-MC rates nominal; chi2 scan in 5% steps (`MeasFakeRateV4/docs/CLOSURETEST.md`).
- **Efficiency of MeasFakeRateV4** (user: it took a long time): string-keyed `FillHist` (`AnalyzerCore.cc:1849`) with ~1-2k fills per selected MC event and ~10^4 fine-binned histograms per job, though the rates use only bin integrals (`parseIntegral.py`); `MotherJetPt` and `RequireHeavyTag` re-run `defineObjects` (`evtLoopAgain`) for loose and tight separately; loose and tight as two full passes; trigger check after `GetAllJets`, noise filter, `GetAllMuons` and veto map (`executeEvent:65-83`); object systematics repeat the selection ~12 times per MC event while affecting only the Z-region normalization; no skim.
- **Survey of 2024 inputs:**
  - all candidate prescaled paths are in the RNTuples; muon paths fire in Muon0/1, electron paths in EGamma0/1 (one file each: e.g. Muon0 Mu8_TrkIsoVVL 524, Mu17_TrkIsoVVL 540 of 54,567; EGamma0 Ele8/12/23 IsoVL_PFJet30 366/586/109 of 48,230). No prescale fields; `HLT_Path.json` lists 109820 /pb for every path.
  - MC: QCD Mu/EM/bcToE-enriched (12 pT bins each used, see 2026-11-27), W 2J FxFx and 4J MLM per flavour, DY 2J/4J, TT powheg (2L2Nu, LNu2Q, 4Q), single top, WW/WZ/ZZ inclusive pythia, WZto3LNu, ZZto4L. No exclusive WW/WZ 2l samples, no QCD HT bins.
  - `HcToWA_Analyzers`: loose/tight bits in `HcToWABase` (muon loose SIP3D < 5, miniIso < 0.4; electron loose SIP3D < 6, miniIso < 0.4, WP90 or MVA-noIso > 0.8/0.5/-0.8).
