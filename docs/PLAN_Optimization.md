# PLAN: HcToWA analyzer consolidation and efficiency (2026-11-28)

**Status: done 2026-11-30** (validated on KNU: bcb270f vs be6e21f bit-identical for all analyzers; TriLepton CPU
x0.376, wall x0.70, tWZ peak RSS 2887 -> 1306 MB; QuantObj within float16 rounding, 0.824 of the size;
`LOG_Computing.md` 2026-11-30, reports `scripts/validation/results/20261130/`).

Two read-only reviews of `HcToWA_Analyzers` (SKNano `HcToWA_Run3` @ bcb270f, ~5.8k lines, 2026-11-28): redundancy
across analyzers, and CPU / memory / output efficiency. The duplicated physics logic was consistent (no selection /
SF / fake-rate / trigger / MET drift between analyzers).

## User decisions

- **2026-11-28: implement Tier 0 and Tier 1** (local, one commit per step, compile check; validation on KNU after 11/30).
  - Tier 0 (no physics change): M1 `RNTupleOutputProfile::Sparse` for SR_* / Train_* (the Fast profile buffered the
    whole tWZ output in RAM, projected ~2.5-3 GB > 2 GB request); C1 TriLepton lepton-count pre-check before the event
    filters and lanes; F1 MeasFakeRate PU-lane NaN (`w0 * pu[1]/pu[0]` with pu[0] = 0); F2 ID-SF / trigger-eff maps
    opt-in (DiLepton, TriLepton); F3 TrigSF "TrigClosure" term removed (always 0, contradicted the user decision in
    `LOG_Trigger.md`).
  - Tier 1 (bit-identical): per-event caches (PU, lepton SFs, trigger SF with one nominal evaluation, b-tag weight;
    JetID seed list; trigger once per event; truth per lepton; nominal MET once; GenLeptonType raw pointers);
    consolidation into HcToWABase + `TriLepHists.h` / `TnPCommon.h` (electron sets named elLoosePt15 / elTightPt15;
    dead code removed). Expected non-bit-identical delta (rounding level): MeasFakeRate MET (float -> double), which
    did not appear in the validation.
- **O2 (ZSTD-5 for the analysis RNTuples): reverted** (user, 2026-11-28 evening: "stay with LZ4-4"). It was without
  effect: `scripts/sknano_merge.py` runs `hadd -fk404` and rewrites every merged RNTuple as LZ4-4. Skims keep ZSTD-5
  (Snapshot path, patch 2026-11-25).
- **O1 = TriLepton flag `QuantObj`, half precision only** (user, 2026-11-28 evening; replaced "16-bit quantized or
  half precision, compare both"): object eta / phi / mass and MET phi as float16 (merge-safe). 16-bit quantized columns
  make hadd abort with ROOT 6.40.02 (`R__unzip_header: error in header`); half-precision masses differ by up to
  4.9e-4 relative.
- **O4 (object lanes for tWZ, 49% of all SR entries) replaced by a Train-tree prescale** (2026-11-28): deterministic
  per-sample prescale of Train_<CH> (splitmix64 of the event number, decorrelated from the event % 5 folds;
  weight_genpu x N, `prescale` field; N in `HcToWA_Analyzers/data/TrainTreePrescale.yaml`). Since 2026-11-30 all
  N = 1 (no prescale, `PLAN_ParticleNet.md` P11); the mechanism stays. SR_* never prescaled.
- **Not now:** O3 (UnclusteredEn lanes -> MET fields in Central, ~1 GB), O5 (3MU copies of electron SF weights,
  w_pdf truncation), O6 (DiLepton weight-lane histograms / veto-map diagnostics behind a flag), O7 (one DiLepton job
  for DIMU + EMU + ZEE).

## Final design (SKNano `HcToWA_Run3`)

Commits: `78d0ac2` Tier 0, `4447fa3` Tier 1 CPU, `cdc519f` consolidation, `f45096c` Train prescale, `face22f` revert
of O2 (`58158f5`), `24b5a23` QuantObj half precision only, `6b1a017` TriLepton e e mu region (flag `Run2E1Mu`),
`cb8a1ab` e e mu ZG region; validated build be6e21f. Module 5767 -> 5983 lines (consolidation -241; caches and two
shared headers added). Not done: HLT scalar handles (would bypass the framework trigger map), TVector2 DeltaR in
TriLepton / GenLeptonType kept (not bit-identical to the framework version), staged Central-result reuse, RunIDCheck.

Validation tools: `scripts/validation/` (`compare_outputs.py`, `compare_production.py`, `set_train_prescale.py`,
`README.md` with the KNU procedure). (run, lumi, event) is not unique in the signal samples (run = lumi = 1; MA90
SR_3MU_Central 42,379 entries, 4,999 keys): comparisons match by key + rank, ParticleNet score files are row-aligned
(`PLAN_ParticleNet.md` P9).
