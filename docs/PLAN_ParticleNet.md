# PLAN: ParticleNet (2024, mH+ = 130 GeV, full mA range)

Milestone: a ParticleNet classifier for the 2024 signal regions, parametric in mA over the full range
(15-125 GeV at mH+ = 130 GeV), trained on the local GPU, and its score used in the templates
(PLAN phase 5). Status: v2 trained, scored, limits at the 23 MC points done (2026-12-01); mA interpolation next. Dated findings in `LOG_EventSel.md` / `LOG_TmpCnstrct.md` /
`LOG_Computing.md`.

## User decisions (2026-11-28)

- **Full mA range.** The network covers all of mA (previous: only 82.5-97.5 GeV, 15 per-point models).
  The background composition changes with mA (conversions / low-mass DY at low mA, WZ / ZZ around the
  Z, ttX higher up), so the training sample design must follow it (P3, P4).
- **Parametric network**, trained on the local host (RTX 2070 SUPER, 8 GB; gamsa RTX 3090 only as a fallback,
  heavily used by another user). **No GA optimisation** this round: fixed hyperparameters.
- **FP32** training.

## What the previous analysis did (B2G-25-013, code is authoritative)

Research summary 2026-11-28 (paths under `docs/previous_analysis/`):

- **Variant:** `ChargedHiggsAnalysisV3/ParticleNetMD` (DisCo mass decorrelation, lambda = 0.1), 15
  classifiers mA = 85/90/95 x mH+ = 100-160 (+2 validation points), used only in 82.5 <= mA <= 97.5 with
  template-sharing groups of +-2.5 GeV; template variable `LR_modified = s_sig / (s_sig + sum w_i s_i)`
  (w_i = background-class fractions in the window), cut at background efficiency 20%.
- **Training trees:** `SKNanoAnalyzer/Analyzers/src/EvtTreeProducer.cc` (MC only), "reduced baseline":
  exact loose-lepton counts per channel (Run1E2Mu: 2 mu + 1 e; Run3Mu: 3 mu, 0 e), OS mu mu with
  M > 12, one pair in 60-120 GeV (!), >= 2 jets; no trigger, no N_b, no tight requirement, no SFs.
  Flat TTree: up to 3 muons, 1 electron, 20 jets (pT, eta, phi, mass, charge, miniIso / b-score,
  isTight), PUPPI MET; weights genWeight x xsec x lumi, PU, prefire.
- **Classes (4):** signal (tight); nonprompt = TTLL MC (9 variants) loose-not-tight + >= 1 b, fake-rate
  weighted; diboson = WZ + ZZ tight with 0 b, rank-based b-jet promotion (conditional tables); ttX =
  ttZ + tZq (no ttH despite the AN). No DY, conversion or ttW.
- **Graph:** nodes = muons, electrons, jets, b jets, MET; 9 features (E, px, py, pz, charge, isMu, isE,
  isJet, isB; no b-score / isolation), k = 4 nearest in Delta R for the first layer; 8-bit era one-hot.
- **Model:** GraphNorm, 3 DynamicEdgeConv (k = 4, residual, BN, dropout 0.4), mean pooling, 2 dense,
  4 logits; weighted CE + 0.1 [dCor(s_sig, m1) + dCor(s_sig, m2)]; batch 512, <= 120 epochs, patience
  10, phi rotation. GA over nNodes / optimizer / scheduler / LR / weight decay on Perlmutter.
- **Splits:** random 5 folds (seed 42, not event number), train 0-2 / valid 3 / test 4, 50k per class
  per fold, class-balanced weights. **Inference** in python SKNano PyAnalyzers on all events (training
  events included in the templates).
- **Issues to fix:** Run3Mu training kept only total charge +1 (the SR uses |sum q| = 1); signal and
  ttX had no b-jet requirement; training trees not at the SR selection; nonprompt / diboson
  validation and test folds are augmented; the "60 < M < 120" requirement restricts training to the
  Z window (fine for 85-95, wrong for the full range).

## Decisions P1-P11 (current; user, 2026-11-28 unless dated otherwise)

- **P1 training trees: a `TrainTree` lane in TriLepton.** MC RNTuple `Train_<CH>` at the SR selection (trigger,
  plateau, jets, 2024 objects with their corrections) with loose leptons (tight flag per lepton) and any N_b, no Z
  window, both charge signs. Fields: per lepton 4-vector, charge, flavour, tight flag (no mini-isolation); per jet
  4-vector and b-tag flag (no b-tag score: it would need a shape-based b-tagging correction); MET pT / phi; the two
  A-candidate masses and the pairing; event number; weights: **generator x pileup only** (any rescale of the central
  weight by SFs would require re-training; a slightly sub-optimal classifier is accepted) and the **fake-rate weight**
  computed in the analyzer (2024 rates). **The same object fields are added to all SR-tree lanes** (`SR_<CH>_<lane>`,
  incl. object variations and the data Nonprompt lane) for the offline scoring.
- **P2 node features:** the previous 9 features (E, px, py, pz, charge, isMu, isE, isJet, isB); no b-tag score, no
  isolation. **No jet charge** (user, 2026-11-28 evening): the previous SKNano also set it to 0 for every jet
  (`AnalyzerCore.cc:942`), so the features are unchanged in practice.
- **P3 mA parametrization: three band networks** (user, 2026-11-28 evening; replaced the window-based
  parametrization, one copy of each background event per template window, which left 3-27% of the background in no
  window at low mA). mA in [15, 80) / [80, 100) / [100, 125] (SignalRegionStudy `interpolation_config.NORM_MA_BINS`;
  on-Z holds 80-95), each 5-fold (15 trainings), no per-mA windows in the training. Signal at its generated mA (all
  passSR events of the band's points, no window requirement); a background event enters a band's network once if its
  A-candidate mass is in the band's mass range, with an mA drawn from the band's signal mA distribution (per channel,
  probability proportional to the point's signal weight; hash of sample, channel, entry, event, band: reproducible,
  independent per band). **Continuous band mass ranges** (user, 2026-11-28 night): per pairing, the hull of the band's
  template windows (belowZ 1E2MU [13.6, 83.5], 3MU low pair [13.55, 61.2] / high pair [53.2, 83.8]; onZ [70.3, 106.6];
  aboveZ [87.6, 141.5]; overlaps 70-84 and 88-107). Events in no band (real SR: prompt 9% / 26%, data LNT 8% / 14%,
  1E2MU / 3MU) lie outside every template window. Scoring routed by the band of the grid mA (79.5 -> belowZ, 80 / 99.5
  -> onZ, 100 -> aboveZ), events in that grid point's template window.
- **P4 classes: 4 classes** - signal, nonprompt, diboson (WZ + ZZ), ttX (ttZ + ttW + ttH + tZq). No conversion class
  (too few weighted MC events in the training selection; e.g. the MA30 e mu mu template had one event carrying 4.6 of
  9.9 events in a bin); "others" not trained. Window composition (v2 templates, % of window background): nonprompt
  37-73 everywhere; WZ+ZZ + ttZ + tZq ~ half at the Z (80-105); conversion up to 10-16 off-Z; ttW up to 13 at high mA
  (e mu mu); others 2-6. All four classes in all three bands (off-Z ttX is 11-23% (belowZ) and
  26-38% (aboveZ) of the window background).
- **P5 nonprompt: TTLL only, signed weights** (user, 2026-11-30; replaced TTLL + TTLJ + DY 2J with the negative-weight
  events dropped, which also removed the NLO negative generator weights of DY and doubled its share).
  Loose-not-tight with N_b >= 1, fake-rate weighted; the weighted CE handles negative weights, DisCo uses |w|. 247k
  events (Sigma w 1082); per band 155k / 80k / 69k. If the statistics turn out short (KS train vs test), the user
  provides TTLL systematic-variation samples (2024 KNU has the nominal TTLL only). Data check done (2026-12-01,
  `LOG_BkgEst.md`): loose-not-tight data vs TTLL alone disagree in SR3Mu at mA >= 80 (19 of 46 KS p < 0.05), agree with
  TTLL + TTLJ + DY 2J (5 of 46; DY 30-60% of the mu mu mu sideband on and above the Z); DY fakes pass the WP more often.
- **P6 diboson: genuine b-tagged WZ + ZZ plus zero-b WZ / ZZ with rank-based b-jet promotion, capped at 3 promoted
  per genuine event** (user, 2026-11-30; replaced "genuine only, no promotion" of 2026-11-28). AN-25-154 method,
  `python/promotion.py`, tables per sample and channel from the 2024 genuine events, nJets and (pT, |eta|)
  calibration; genuine + promoted carry the genuine yield, split by event count. 830k events (207k genuine).
  Validation plots `ParticleNet/plots/AN/2024/promotion/` (n_b fractions within 0.5%, leading b-jet pT flat after
  calibration; leading-jet pT of ZZ ~10% residual).
- **P7 mass decorrelation: DisCo on the in-window mass position**, Delta_k = (m_k(mu mu) - mA) / sigma_eff(mA) for
  the OS pairs k (channel's fitted x0 and sigma_eff, assigned mA for background), lambda = 0.1 fixed (no scan), over
  the background events of each batch: loss = CE + lambda [dCor(s_sig, Delta_1) + dCor(s_sig, Delta_2)]; mu mu mu uses
  both OS pairs; e mu mu has only Delta_1, and the Delta_2 term is computed over the mu mu mu events of the batch only
  (mask), so both channels train together. **Delta_k not clipped** in the first try (user, 2026-11-28 night).
- **P8 splits: 5-fold cross-training.** Folds by `event % 5`. Network j: test fold j (never seen), early-stopping fold
  (j+1) % 5, training on the other three. Every event (MC, SR data, data sideband) is scored by the network of its
  fold. Checks: (1) per network, training vs held-out score distributions per class and band (ROC/AUC, KS);
  (2) fold-to-fold consistency; (3) the same fold rule for data, the P5 data check per network; (4) optional: one
  process' template from network j alone vs the fold-wise one.
- **P9 inference: offline python on the local GPU.** Reads the SR RNTuples (object fields of P1), scores each event
  with its fold's network (P8) for every lane, SR data and the data sideband. Score files are **row-aligned friends**
  of the input RNTuples (one file per sample, same RNTuple names and entry order; amended 2026-11-28: (run, lumi,
  event) is not unique in the signal samples), so SignalRegionStudy `sample_reader` aligns by entry; the event key is
  only a check. Score files go to our SKNanoOutput on /pnfs for the KNU chain (or the chain runs locally). No PyG in
  SKNano's environments.
  Confirmed (user, 2026-12-01) against inference inside SKNano: offline keeps retraining cheap (rescoring in minutes,
  no production), scores only the mA points used (parametric network: 23 MC or 376 grid points), reuses the tested
  fold / band routing; SKNano inference (libtorch or ONNX, k-NN EdgeConv export) only for a final round once the
  networks are frozen. Input trees: production `Run1E2Mu_Run3Mu_SRTree_RunSyst_BTagEffHists_HcToWAObj` (SKNano
  1114328, submitted 2026-12-01 00:23).
- **P12 template use: decided (user, 2026-12-01): as the previous analysis.** `LR_modified = s_sig / (s_sig + sum_i w_i s_i)`
  (w_i = background-class fractions in the window, per channel), **fixed working point at 20% background efficiency**
  per mass point and channel ("not only for discrimination, but also remaining background statistics for the fit"),
  then the Baseline templates and fit. First pass: belowZ + onZ MC points (scores of `models/v2`, `--bands belowZ onZ`),
  aboveZ when its networks finish; interpolated grid later. Implemented as method `ParticleNet` in SignalRegionStudy.
- **P10 environment: a separate env `PNet`** (NanoV15 reverted: triton needs gcc < 16, which broke ROOT's interpreter).
  `PNet` (local, `config/env/PNet_local_explicit.txt`): python 3.14, pytorch 2.14.1 (cuda134_mkl), pytorch_geometric
  2.8.1, pytorch_cluster 1.6.3 (CUDA 13.4), triton 3.7.1, cuda-cudart-dev 13.5, uproot 5.7.8, awkward, numpy,
  scikit-learn, pyyaml; **no ROOT** (RNTuples read with uproot). Training, scoring in PNet; plots in NanoV15 with
  plotter.py. Driver 620.70 (CUDA 13.5).
  - PyG 2.8 `DynamicEdgeConv` needs pyg-lib >= 0.6: the layer is `torch_cluster.knn_graph` + PyG `EdgeConv`.
  - `torch.compile` works with the k-NN call excluded from tracing (`torch.compiler.disable`): eager 50 FP32 steps
    0.40 s, compiled 0.32 s (x1.26) (`ParticleNet/test/compile_test.py`).
- **P11 weights and class balance: physical weights, no prescale** (user, 2026-11-30; replaced the per-sample Train
  prescale: the rule thins each sample to the heaviest per-event weight of its class and only removes statistics).
  Class rescaling per split per network (as ParticleNetMD `_balance_and_shuffle`: each class to the total weight of
  the heaviest class; replaced the per-window cells of 2026-11-28). ttX 542k events.
- Implementation choices (configs, adjustable): graph feature mA / 100 only (no era / channel flag); edge dropout 0.4
  and ReduceLROnPlateau on the training loss kept from ParticleNetMD; early-stopping pairs shuffled once, |w| in DisCo
  (2026-11-30 fixes).

## Status

- **Step 1 done:** object fields in all `SR_<CH>_<lane>` RNTuples and the MC-only `TrainTree` flag -> `Train_<CH>`
  (SKNano bcb270f; lep_pt/eta/phi/mass [3, muons first], lep_charge, lep_isMuon, lep_isTight, jet_* with
  jet_isBtagged [UParT M], MET, mass1/mass2, nTight, allTight, passSR, weight_genpu = gen x xsec x lumi x PU,
  weight_fake = -prod(-f/(1-f)) over loose-not-tight leptons (1 for all-tight), category + lep_genType, matchedPair;
  SR RNTuples ~1.6 -> ~7.6 GB). First Train test after the downtime (2026-11-30, be6e21f, 38 class samples, 524 MB;
  validation vs bcb270f bit-identical, `LOG_Computing.md`). The conversion-sample filter is not applied in Train
  (`category` stored); not relevant to the current classes (P5 TTLL only).
- **Steps 2-4 code** (`ParticleNet/python/`: `build_dataset.py`, `train.py`, `score.py`, `bands.py`, `promotion.py`,
  model / losses / weights modules; configs `bands.json`, `windows_grid.json` (376 grid windows), `classes.json`,
  `training.json`): synthetic bench all pass (`test/results/synthetic_bench_bands_20261128.json`); cost 3.3-6.2 h at
  40 epochs, 10-19 h at 120 epochs for 15 trainings (`test/results/cost_estimate_bands_20261128.json`).
- **Done (2026-12-01):** v2 (15 networks, 120 epochs; test AUC 0.81-0.85; still improving slowly at epoch 120),
  offline scores `v2_belowZ_onZ`, `v2_aboveZ` (local and /pnfs), P5 data check, limits at the 23 MC points
  (ParticleNet / Baseline 0.56-0.85; `LOG_Result.md`). Reference: BDT on high-level features, onZ, signal vs background
  AUC 0.945 (0.74 without the mass inputs).

## Steps

1. TrainTree lane in TriLepton: done (above).
2. Dataset builder (graphs, mA assignment, classes, weights, folds) and its validation: done (v2).
3. Local training (fixed hyperparameters), monitoring of loss / AUC per band and class: done (v2).
4. Inference on the SR RNTuples, templates with the score (working point per grid point), limits; compare
   with the Baseline limits and B2G-25-013: done at the 23 MC points (2026-12-01).
5. **mA interpolation, option A (user, 2026-12-01): one ParticleNet cut per Baseline template-sharing group.**
   The 376-point grid and its 88 groups (`SignalRegionStudy/configs/grid.json`) are the Baseline ones; every member
   uses its seed's cut and the seed's background templates (as the Baseline backgrounds and the previous analysis'
   ParticleNet arm). Differences from the previous arm: the networks are parametric, so every seed is scored at its
   own mA (not only mA = 85/90/95), and the reach is the full grid 15-125.
   Seeds: the Baseline seeds everywhere, not the simulated points as in the previous arm (user, 2026-12-01, no hybrid):
   a +-2.5 GeV group around a simulated point spans 5-18 sigma_eff below 50 GeV (LOG_TmpCnstrct 2026-12-01).
   - 5.1 Seed windows `ParticleNet/configs/windows_seeds.json` = the Baseline interp-signal template windows
     (`interpolation_config.interp_window` of `polynomials.json`, per study channel; pairing by the SR3Mu rule).
     Score the SR RNTuples at the 88 seeds (score tag `v2_seeds`, all bands; signal MC included for 5.3).
   - 5.2 Working point per seed: LR_modified with the class fractions in the seed window, threshold at 20% of the total
     background (as the MC points; no signal needed).
   - 5.3 Signal efficiency model: eps(m; s) = signal of mass m in the seed-s window passing the seed-s cut. Done
     2026-12-01 (`measPnetInterpEff.py`, `results/json/pnet/2024/interp/eff_study.{json,txt}`). A smooth E(mA) through
     the own-WP MC efficiencies does not close below 80 GeV (chi2/ndf 2968/12 e mu mu, 992/10 mu mu mu; rms 8% / 4%):
     the efficiency follows each seed's threshold, which sits on a few background events. Model adopted
     (threshold-aware): eps(s) = linear interpolation in mA between the bracketing MC points of the band, each with the
     seed's class fractions and threshold; direct value at MC-point seeds; one neighbour at the band edges (seeds 76,
     78, 96, 98). LOO (5 GeV, interior): rms 0.7-1.6%; edges 1.4-4.3%; MC members (1-2 GeV): |r| <= 0.7%.
   - 5.4 Shape: Baseline parametric shape reused; DCB of the MC signal before / after the cut (shift of x0 and
     sigma_eff in sigma_eff units). Adopted (user, 2026-12-01): the cut-induced shift and width terms are added in
     quadrature to the Baseline CMS_interp scale / resolution nuisances (the previous arm replaced the width term).
   - 5.5 Production: interp-signal templates with --method ParticleNet (seed: backgrounds with its cut; members:
     Baseline yield x eps model x Baseline shape), datacards, limits on the 376 points; closure against the direct-MC
     ParticleNet limits at the 23 MC points; comparison with the Baseline interpolated limits.
   Gate (user) after 5.3-5.4: the eps model, the closures and the nuisance sizes, before 5.5.
   Limits of 5.5 on condor (user, 2026-12-01); KNU dCache outage until ~2026-12-07 (LOG_Computing): test the read
   access of the job inputs first.
   **5.5 done 2026-12-01 with method ParticleNetPF (6.3)**: condor 2257258, 87 groups + MA64 test, 376/376 points;
   closure interp / direct-MC at the 23 points 0.964-1.109 Combined (median 1.015); interp PF / Baseline interp
   0.52-1.05 (median 0.694) (LOG_Result 2026-12-01). The pass-only (--method ParticleNet) grid was not produced.
6. **Pass / fail categories (user proposal, 2026-12-01).** Per mass point and channel two templates in the same window:
   pass (LR_modified >= threshold, the current ParticleNet templates) and fail (the complement, NaN = no score counted
   as fail), fitted together. The fail category is background-dominated and constrains the background normalizations
   (nuisances correlated between the two), and it keeps the signal that fails the cut. Pass + fail = the Baseline
   selection event by event: closure check of the yields per process.
   - 6.1 Mechanics at the 23 MC points: PNetSource cut region pass / fail; template method ParticleNetFail (inverted
     cut, own adaptive binning); method ParticleNetPF = combineCards of the pass and fail datacards per channel and
     Combined; limits; compare with ParticleNet (pass only) and Baseline.
   - 6.2 Migration nuisances: MC backgrounds need none (Asimov fit: the fail region leaves their normalizations at the
     prior; the cut acts as an event selection, user 2026-12-01). Nonprompt (option (a), user): MC closure of the
     fake-rate pass fraction (checkNonpromptMigration.py), lnN CMS_B2G25013_PNet_np_migration_<channel> anti-correlated
     between pass and fail; limits change <= 1.1% (TT closure) / <= 3.9% (envelope with DY) (LOG_SystUnc 2026-12-01).
   - 6.3 Interpolated grid: members' fail signal = Baseline yield x (1 - eps) with the same eps model (5.3). Done with
     5.5 (above).
   - 6.4 B2G statistical tests with the ParticleNetPF datacards (Combined, Asimov, MA30/60/90/110; done 2026-12-02,
     SignalRegionStudy `scripts/runB2GTests.sh --method ParticleNetPF`, SRS d9a86da / d60e7a9): fits converge
     (status 0, covQual 3); r = 1 +0.22/-0.20 (MA30) to +0.42/-0.39 (MA90); at MA90 nonprompt_mu 0.54, migration
     SR3Mu / SR1E2Mu 0.83 / 0.86 (MA110: 0.57, SR3Mu migration 0.65); injection (r0, -1 sigma, median, +1 sigma; 500
     toys): pull means -0.12 to +0.06, widths 0.97-1.09, except MA30 r0 (width 0.78: fits at a lower bound on r just
     below 0, open); backgrounds x10 pull means -0.18 +- 0.05 (MA30, open), +0.06, +0.09, -0.04, widths 0.98-1.05;
     Asimov GoF p = 1 (LOG_Result 2026-12-02).
