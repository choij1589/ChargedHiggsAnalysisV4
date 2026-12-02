# LOG: Computing

Decisions and findings about the computing setup (KNU, SKNano, storage). Newest entry first. Each entry: date, what was decided or found, why, and where it is implemented.

## 2026-12-02 (SignalRegion merged into SignalRegionStudy)

- User decision: the signal-region plotting moves into the SignalRegionStudy repository, which stays a separate
  repository (submodule `SignalRegionStudy/`). The `SignalRegion/` module is removed from ChargedHiggsAnalysisV4.
- Path mapping (SignalRegionStudy 44b3952): `SignalRegion/{python,scripts,results/2024,plots}/X` →
  `SignalRegionStudy/{python,scripts,results/2024,plots}/X`, file names unchanged (`common.py`, `plot*.py`,
  `sbEEMu.py`, `runSBeemu.sh`, `sb_eemu.{json,txt}`, `plots/{AN,PW}/2024/...`). Dated log entries before this one
  keep the old paths.
- The plot scripts still need the ChargedHiggsAnalysisV4 checkout (`Common/Tools/plotter.py`, `TriLepton/python`,
  `SKNanoOutput/`) and are not run in the KNU clone. `plotLimits.py --style an` rerun from the new place: PNGs
  identical to the old ones.
- Updated: the AN `%% src:` lines and the repository path in `Appendix/Result.tex` (176 references),
  `docs/PLAN_Plotting.md`, `check_plots.py` (`git ls-files --recurse-submodules`, so the submodule scripts are
  audited).

## 2026-12-02 (duplicate cleanup; local B2G test runs)

- Duplicate scan (md5 over the repository, 255 groups of identical files). Most are by design and kept: AN / PW copies
  of the yields, the jet-veto simulation plots, `SignalRegionStudy/configs/convsf_HcToWA.2024.json` (copy of
  `TriLepton/results/2024/convsf_HcToWA.json`), the `OldBTagMap` archive, gitignored KNU logs. Removed:
  `TriLepton/plots/AN/2024/EEMu/2E1MU_TTZ_*` (14 files, identical to the current plots of the same region).
- KNU clone `/d0/scratch/choij/SignalRegionStudy`: the untracked result JSONs that duplicated the committed ones were
  removed and the clone pulled (clean, at 4980168 then). The stash "knu results before pull 2026-12-01"
  (c511b9958601ff227caf5ac221a11802e8d26041) was dropped: superseded Baseline results (point JSONs different only in
  the Asimov "obs" value, merged files by < 1%). The temporary `read_summaries_tmp.py` was removed.
- Deleted on the user's decision (2026-12-02; older versions in the local mirror `/mnt/SKNanoOutput_Run3`, not exact
  duplicates, no code reads them): `SignalRegionStudy/2024/HcToWABTagEff_v1` (45 MB), `ParticleNet/2024/datasets/v1`
  (2.1 GB, superseded by v2), `Validation/TriLepton` (4.8 GB; its reports stay in `scripts/validation/results/20261130/`). `HcToWABTagEff_v2` is kept (read by the Baseline injection plots). The condor log
  directory `jobs_groups_20261201_174912_919193` (701 MB) is kept. Two AN figures without a reference in the text were
  kept: `Figures/DiLepton/2024/DIMU/NoDblMuTrigSF/pair_mass.png` (its source is gone) and
  `Figures/DiLepton/2024/EMU/Central/bjets_size.png` (differs from its source).
- B2G tests of ParticleNetPF run locally (`scripts/cmssw_local.sh`, `SRS_WORKDIR=/mnt/.../HcToWAPNet_v1`, logs in
  `logs/b2g/`). The first run (2026-12-01 evening) stopped at the injection collect step: argparse read `--r-range -3,3`
  as an option. `runB2GTests.sh` now passes `--r-range=LO,HI` to `collectInjection.py` (the shell scripts keep the
  space form) and accepts `--r-range=`/`--bkg-r-range=`; the collect and the backgrounds x10 step were run on
  2026-12-02 (SRS d9a86da, d60e7a9). Watchers on `pgrep -f <script>` match their own command line: wait on log
  markers instead.

## 2026-12-01 (ParticleNet grid on condor despite the dCache outage)

- Read test of the ParticleNet inputs on /pnfs (2 MB of each file over xrootd from knu1): 4 of the 87 files of
  `TriLepton/Run1E2Mu_Run3Mu_SRTree_RunSyst_BTagEffHists_HcToWAObj/2024` unreadable (DYto2Tau_2J_MLL50toInf, Muon0_H,
  Muon1_G, TTToHcToWAToMuMu-MHc130_MA80). User: re-copy, then condor. The local copy was streamed to
  `/pnfs/.../SKNanoOutput/TriLepton_KNUrecopy/<same tag>/2024` (87 files, sizes verified; same tag name, so the input-tag
  checks of the working points hold; the jobs get `SRS_INPUT_BASE=root://cluster142.knu.ac.kr//store/user/choij/SKNanoOutput/TriLepton_KNUrecopy`).
  Seed scores `ParticleNet/2024/scores/v2_seeds` copied (174 files with the JSON sidecars, verified). Read test of the
  174 new files: all readable.
- KNU clone `/d0/scratch/choij/SignalRegionStudy` was at aafed83 with 26 modified result JSONs (older Baseline campaign,
  different from the committed v3 ones): stashed ("knu results before pull 2026-12-01", kept), pulled to e654d4d.
- Condor: `automize/submit.sh groups --method ParticleNetPF` (new), output tag `HcToWAPNet_v1` (new on /pnfs), memory
  6 GB; test group MA64 cluster 2257257 (34 min, limits identical to the local run), the other 87 groups cluster
  2257258.

## 2026-12-01 (T3_KR_KNU dCache disk failure)

- KNU operations notice (2026-12-01): a disk failure on one dCache storage server. Some files on it cannot be read over
  XRootD or NFS (jobs fail with access errors or timeouts); new writes go to the other servers. Recovery expected around
  2026-12-07; failed jobs are to be resubmitted after the recovery notice.
- Our state: no condor jobs on knu, knu1, knu2 (checked 2026-12-01). The ParticleNet interpolation (seed scoring, seed
  working points, efficiency study) runs locally on `/mnt/SKNanoOutput_Run3` and is not affected.
- Until the recovery notice: no KNU job that reads `/pnfs` (RNTuples, skims, SKNanoOutput); if one is needed, first test
  the read access of its input files.

## 2026-12-01 (ParticleNet score friends on /pnfs)

- Score friends `v2_belowZ_onZ` and `v2_aboveZ` (87 ROOT + 87 JSON each, 4.8 GB) copied from the local
  `/mnt/SKNanoOutput_Run3/ParticleNet/2024/scores/` to `/pnfs/.../SKNanoOutput/ParticleNet/2024/scores/<tag>/` (stream over
  ssh into `xrdcp --posc -` on knu1, no overwrite); sizes verified file by file. SignalRegionStudy `chain.json
  particlenet.scores.base` points there, so KNU jobs read them without overrides. `scores/v2_train` (Train trees of
  TTLL / TTLJ / DY, P5 data check only) stays local.
- A one-file test of the stream copy left `/pnfs/.../SKNanoOutput/ParticleNet/2024/scores/test_copy/` (one 2.6 kB JSON),
  removed with the user's approval (xrdfs rm, rmdir; 2026-12-01).

## 2026-12-01 (SR production with the ParticleNet object fields)

- `KNU/hcto_prod/submit_srobj.sh` (user: "prepare the trees"; P9 offline scoring kept): SKNano 1114328, flags of the final
  production + label HcToWAObj, 144 jobs (00:23), 87 files, 6.7 GB, copied to local
  `SKNanoOutput/TriLepton/Run1E2Mu_Run3Mu_SRTree_RunSyst_BTagEffHists_HcToWAObj/2024/`.
- **Check against the final production** (`compare_production.py`, `HcToWABTagEff` vs `HcToWAObj`): every histogram of the
  87 files identical, all 1779 RNTuples with the same entries and every common field identical; the only differences are
  the 14 object fields (lep_*, jet_*, MET_pt/phi) present only in the new trees. RNTuples 1.6 -> 7.2 GB.
- SB eemu production `Run2E1Mu_SRTree_RunSyst_HcToWABTagEff` (SKNano 1114328, `submit_sb_eemu.sh`) done, 71 files, 1.5 GB,
  local; results in `LOG_Result.md` 2026-12-01.

## 2026-11-30 (after the KNU downtime: TrainTree test, validation of the optimized analyzers)

- KNU back 11/30 ~17:50. `submit_train_test.sh` (the first launch died silently: `set -u` + `source setup.sh`; removed):
  pull + build be6e21f, TriLepton `Run1E2Mu,Run3Mu,TrainTree,TrainTest` on the 38 ParticleNet class samples, 69 jobs, all
  done by ~20:00; 524 MB, copied to local `SKNanoOutput/TriLepton/Run1E2Mu_Run3Mu_TrainTree_TrainTest/2024/`.
- **Validation bcb270f (REF) vs be6e21f (NEW): identical.** `submit_val.sh all` (both builds sequential in the one checkout,
  runs self-contained; checkout back on HcToWA_Run3 be6e21f). Full skims: TriLepton MC (TTLL, WZ, DY 2J, MA90, tWZ) and data
  (MuonEG, Muon0 era G), ClosFakeRate (TTLL, TTLJ), MeasFakeRate skims (Muon0 / EGamma0 G, QCD 20-30 MuEnr / 30-50 EMEnr);
  trimmed (job 1, 3 files): DiLepton DiMu / EMu (TrigDZ) / ZEE (TrigSF), MeasFakeRate prompt MC, MeasTrigEff (4 setups),
  Muon / ElectronTnPProducer. 70 file pairs in 15 comparisons, all bit-identical (histograms bin by bin, RNTuples entry by
  entry; only `Train_*:prescale` ignored, the new field). No MeasFakeRate MET rounding difference appeared.
  Performance (TriLepton MC, same jobs): CPU x0.376 in total (TTLL 0.29, tWZ 0.27, DY 0.50, WZ 0.69, MA90 0.44), wall x0.70;
  peak RSS of the tWZ job 2887 -> 1306 MB (M1). RNTuple size NEW/REF 1.010 (prescale field).
- QuantObj (half precision, NEW vs NEW+QuantObj): RNTuples 0.824 of the size; all differences within the float16 rounding
  (eta / phi abs <= 9.8e-4 = half ulp for |x| < 4; masses rel <= 4.9e-4); histograms identical. The relative bound
  fails only near 0 (subnormal half precision), so eta / phi need the absolute bound (README table updated).
- Default merge (WZ, hadd -fk404) of the NEW build: 32 RNTuples with entry counts = sum of the job shards, histogram integrals equal.
- Reports: `scripts/validation/results/20261130/`; outputs local `SKNanoOutput/Validation/`.
- Prescale script fix: the nonprompt class of `set_train_prescale.py` lacked N_b >= 1 (build_dataset.py `lnt_b` has it).

## 2026-11-28 evening (HcToWA optimization, local only; PLAN_Optimization)

- **Implemented in SKNano `HcToWA_Run3`** (local clone, compile check `scripts/sknano_check_build.sh`, no new -Wall -Wextra warnings), one commit per step: 78d0ac2 Tier 0 (M1 Sparse SR/Train RNTuples, C1 TriLepton lepton-count pre-check before the filters, F1 MeasFakeRate PU-lane NaN, F2 opt-in ID-SF / trigger-eff maps, F3 no TrigClosure term), 58158f5 O2 (ZSTD-5 for SR/Train/TnP RNTuples; **reverted the same evening, face22f**: user "stay with LZ4-4", PLAN_Optimization), 4447fa3 Tier 1 CPU (per-event caches, bit-identical), cdc519f Tier 1 consolidation (HcToWABase, `TriLepHists.h`, `TnPCommon.h`), 513d070 O1 as option (TriLepton flag `QuantObj`; half precision only since 24b5a23), f45096c Train prescale (`data/TrainTreePrescale.yaml`, all N = 1). Module 5767 -> 5983 lines (caches + shared headers; the consolidation step itself -241).
- **Local framework patches** (AnalyzerFramework, in the same commits): `PassJetVetoMap(jets, vetoJetIndices, category)` overload (the old overload calls it). `RNTupleHandle::SetCompression` and `SetQuantized` were added and removed again with the O2 revert (face22f) and QuantObj half-precision-only (24b5a23).
- **Found:** the skim Snapshot path already writes ZSTD-5 (patch 2026-11-25), not LZ4-1 as PLAN_Optimization O2 said; unchanged.
- **Validated on KNU 2026-11-30** (entry above): identical to bcb270f.

## 2026-11-28 late afternoon (ParticleNet environment)

- **`PNet` env (local, PLAN_ParticleNet P10, user):** python 3.14, pytorch 2.14.1 (cuda134_mkl), pytorch_geometric 2.8.1, pytorch_cluster 1.6.3 (CUDA 13.4), triton 3.7.1, cuda-cudart-dev 13.5, uproot, awkward, numpy, scikit-learn, pyyaml; no ROOT. Lock `config/env/PNet_local_explicit.txt`. Compile test `ParticleNet/test/compile_test.py` (eager 0.40 s / compiled 0.32 s for 50 FP32 steps, 221 MB).
- **Lesson: keep torch out of NanoV15.** Installing the torch stack into NanoV15 forced gcc < 16 (triton), which broke ROOT's interpreter; NanoV15 was recreated from its lock (`config/env/NanoV15_local_explicit.txt`, 307/307, ROOT clean). An explicit-lock install does not replace newer same-name packages: recreate, do not reinstall over.
- **pip packages are not in the conda locks:** listed in `config/env/NanoV15_pip.txt` (install after the lock with `pip install --no-deps -r`); `cmsstyle` 0.5.0 reinstalled locally and on KNU.

## 2026-11-28 afternoon (cleanup, user approvals)

- **Deleted (user approval):** the PreBTagEff TriLepton outputs on /pnfs (10 data files + provenance, superseded by HcToWABTagEff; tag dir removed); on /d0 the damaged `envs/{Nano,NanoV15}_purged_20261128`, the damaged package cache `micromamba_envs/pkgs` (the repair used `pkgs_20261128`) and the empty failed run dir `2026_11_28_085515_DiLepton_...` (`hcto_prod/cleanup_20261128.sh`).
- FitDiagnostics (MA30/60/90/110, cluster 2256079) approved until 17:00 before the downtime; outcome in `LOG_Result.md`.

## 2026-11-28 morning (purge repair, final production; KNU downtime 11/28 20:00 - 11/30 20:00)

- **KNU downtime** (T3_KR_KNU scheduled, 11/28 20:00 - 11/30 20:00): user, wrap up the KNU work before 18:00 and bring the outputs home.
- **Purge repair (user approval 08:00):** `hcto_prod/repair_purge_20261128.sh`, `repair_part2_20261128.sh`. Fresh package cache `micromamba_envs/pkgs_20261128` (the purge left partly deleted packages in `pkgs/`, which micromamba would link silently). Nano recreated from its lock (428/428, ROOT 6.40.02); libtorch by SKNano's `install_libtorch.sh`; NNPDF31 nlo/nnlo sets (104 files each); SKNano build BUILD_RC=0 (includes c657425); NanoV15 recreated from a lock rebuilt from its own conda-meta (url#md5, `hcto_prod/NanoV15_knu_explicit.txt`; ROOT 6.40.02, uproot 5.7.8). The CMSSW_16_0_0 area of the SRS clone was not rebuilt (Combine ran after the purge).
- **Final production** (`hcto_prod/submit_final_btageff.sh`): TriLepton SR trees with the HcToWA b-tag map, all data + 63 MC, tag `Run1E2Mu_Run3Mu_SRTree_RunSyst_BTagEffHists_HcToWABTagEff` (label flag HcToWABTagEff; /pnfs is write-once); DiLepton EMU MC (22 samples, flags RunEMu,RunSyst,TrigDZ,HcToWABTagEff) for the b-tag check (`submit_final_emu.sh`). **Complete 11:30:** 87 TriLepton outputs (24 data, 63 MC) and 22 DiLepton EMU outputs on /pnfs; local copies `SKNanoOutput/TriLepton/Run1E2Mu_Run3Mu_SRTree_RunSyst_BTagEffHists_HcToWABTagEff/2024/` (1.5 GB), `SKNanoOutput/DiLepton/RunEMu_RunSyst_TrigDZ_HcToWABTagEff/2024/` (83 MB). Check (`TriLepton/python/checkSRTree.py` vs V2): data identical bin by bin, MC differ (b-tag map, expected), RNTuple sum(weight) = SR histogram integral everywhere, no blinding violation.
- **Finding (/d0 purge during the production):** empty `output/` dirs of fresh run dirs were removed, so nodes failed with exit 6 (`cannot create partial output .../hists_0.root.partial`), and **the DAGs still exited with STATUS 0** (failed sub-DAG not propagated). Lesson: check the output count, not the DAG status. Fix: `hcto_prod/guard_outdirs.sh` (keeps `output/.keep`), missing samples resubmitted with `submit_final_missing.sh`.
- **Finding: CMSSW_16_0_0 crashes with `*** Break *** illegal instruction` on the x86_64-v2 workers** (text2workspace; pool: 52 v2, 6 v3, 10 v4 machines; knu1 itself is v2): v2 31 of 31 failed, v3/v4 5 of 5 OK; also the cause of the unexplained text2workspace failure of the chain test. Fix: `automize/submit.sh` requires `Microarch =!= "x86_64-v2"` (SRS 77de626); text2workspace retried up to 3 times with the log head printed (803b771).
- **SRS** `configs/chain.json`: input tag = the final production, output tag `HcToWABTagEff_v1` (SRS 0e9c129); interpolation chain (`automize/submit.sh interpolation --stages all`) on condor. Test outputs `ValChainTest_v1` (/pnfs) and `results_valtest` removed (user approval).

## 2026-11-28 (SignalRegionStudy environment; step A code on KNU; validation)

- **Repository** `github.com/choij1589/SignalRegionStudy` (`main`; created by the user 2026-11-27): submodule `SignalRegionStudy/` of this repository; KNU clone `/d0/scratch/choij/SignalRegionStudy`.
- **CMSSW_16_0_0 + Combine v11.1.0** (`scripts/setup_cmssw.sh`, user recipe, clean build with n-2 cores, ~12 min on knu1): KNU built in the clone (ROOT 6.36.07; combine, combineTool.py, plotImpacts.py OK). Local `~/local/workspace/CMSSW_16_0_0` (symlink `Common/CMSSW_16_0_0`, git-ignored) in the el9 container (`apptainer exec --no-mount bind-paths -B /cvmfs -B /etc/cvmfs -B $HOME .../cmssw/el9:x86_64`: the host's /etc/vomses bind fails otherwise); the container has no DNS, so Combine is cloned on the host; `scram b clean` stalls for > 1 h on the cold local cvmfs.
- **Gate G3 (pass):** Combine v11.1.0 on the previous MHc130_MA90 Run2 Combined datacard reproduces the stored v10.5.1 AsymptoticLimits exactly (exp-2..+2, obs; `SignalRegionStudy/results/gates/g3.json`). **G2 (pass, agent):** ported template step under ROOT 6.36.07 on the previous Run2 MHc130_MA90 signal: DCB fit to <= 3e-9 of the frozen ROOT 6.30 fit, identical bin edges and signal templates (`results/gates/g2_*.json`; backgrounds and systematic templates not in the local previous inputs). The previous "ROOT 6.36 segfaults template making" was a double free (`TH1::Clone` owned by Python, then `Delete()`), removed in the port.
- **SKNano step A** (`HcToWA_Run3` 086164e, 5a9960d, 89a2d34; knu1 build BUILD_RC=0): TriLepton SRTree / RunSyst / BTagEffHists, per-flavour nonprompt lanes, DiLepton MeasBTagEff, GetSignalSumW.
- **Validation** (`hcto_prod/submit_srtree_val.sh`, flag Val): TriLepton on MuonEG (8 eras), DYto2Mu 2J MLL50, MHc130_MA90, WZ: all histograms identical to V2 bin by bin (only the new Nonprompt_{Mu,El} lanes and tagging# histograms added), RNTuple sum(weight) = SR histogram integral for every Central / Nonprompt RNTuple, data only SR_1E2MU_Nonprompt (blinding), signal w_scale / w_pdf / w_ps lengths 9 / 103 / 4 (`TriLepton/python/checkSRTree.py`). GetSignalSumW on the 23 signal samples: sumW equal to CommonSampleInfo; scale variations change the inclusive yield by up to -21% / +28%, PS < 0.2%, alpha_s -2.2 / +2.4%.
- **Gate G1 (pass):** ROOT 6.36.07 (CMSSW_16_0_0, knu1, over xrootd) reads the TriLepton RNTuples written by 6.40.02 with identical results (entries, sum of weight, weight_* fields, w_scale / w_pdf vectors, uint64 event): MHc130_MA90 SR_3MU_Central 42379 entries, 44.36; MuonEG_G SR_1E2MU_Nonprompt 863, 205.9707.
- **b-tag efficiencies** (DiLepton MeasBTagEff on TTLL): `BTagEff/python/makeBTagEff.py` -> `BTagEff/results/2024/btaggingEff_HcToWA.json` (SKNano's converter functions with era 2024; needs uproot, added to NanoV15 locally and on KNU), table and plots `BTagEff/plots/AN/2024/`. Against the approximate map in use (ratio new/old at bin centres, corrected 2026-11-28 by the an-writer check): b 0.983-1.014 for pT < 300 GeV and |eta| < 2.1, 0.946-0.982 at |eta| > 2.1, down to 0.865 above 300 GeV; light 0.34-0.77 below 200 GeV (|eta| < 2.1); c 0.99-1.68. **Approved by the user 2026-11-28, installed:** `HcToWA_Analyzers/data/2024/BTagEff/btaggingEff_HcToWA.json`, loaded by `HcToWABase::LoadBTagCorrections` unless flag `PreBTagEff` (SKNano c657425).
- **Production with the approximate map** (`submit_srtree_pre.sh`, tag `..._PreBTagEff`): killed by the KNU scratch purge at 03:48 (10 data files done, deleted 2026-11-28 afternoon); superseded by the final production (morning entry).
- **Finding: the KNU scratch purge (03:30-04:00) removes files inside environments and externals**, not only whole directories: SKNano's `Nano` env (stdlib, `bin/root`), 321 directories in `NanoV15/lib`, the package cache `pkgs/`, libtorch and part of `lhapdf/data` under `SKNanoAnalyzer/external/`, and `SignalRegionStudy/CMSSW_16_0_0/{config,tmp}`; every job after 03:48 failed (exit 127). Repair inputs: `config/env/sknano_Nano_knu_explicit.txt` (= damaged conda-meta, 428/428), `KNU/hcto_prod/restore_nano_env.sh`, `config/env/NanoV15_local_explicit.txt`, SKNano `bootstrap.sh` externals, `scripts/setup_cmssw.sh`. Repaired 2026-11-28 morning (user approval; Nano is otherwise not modified).
- **SRS chain test on the Val inputs** (`ValChainTest_v1`, mechanics only, not a physics result): fixes from it: the TFile.Open pythonization of ROOT >= 6.32 raises OSError instead of returning null, so "missing file = absent process" never ran (`sample_reader.py`, SRS b6bbfe5); `submit.sh` passes SRS_RESULTS_DIR to the jobs (f652657); `run_point.sh` prints the log tail and the datacard on failure (e5b04f0). Full chain then ran with all products staged out. The one text2workspace failure was the x86_64-v2 crash (morning entry).

## 2026-11-27 (TriLepton V2 production)

- **Production** `hcto_prod/submit_trilep_v2.sh` (flags Run1E2Mu,Run3Mu,V2 -> `SKNanoOutput/TriLepton/Run1E2Mu_Run3Mu_V2/2024/`), after a 3-file test (`trilep_test2.sh`, logs `trilep_test2_logs.tgz`): status 0; local copy (86 files, 16 MB). measConvSF on V2: convsf.txt, cr_summary.txt, convsf_HcToWA.json byte-identical to the first production. Superseded as the analysis input by the final production (2026-11-28 morning).

## 2026-11-27 (GitHub; local compile check of SKNano; /d0 slowness)

- **GitHub (user):** `ChargedHiggsAnalysisV4` pushed (`main`; AN, previous-analysis links, `docs/CMS` and `SKNanoOutput` excluded by `.gitignore`); SKNanoAnalyzer branch `HcToWA_Run3` pushed (`957557e`: `HcToWA_Analyzers` + framework patches; the local `.gitignore` edit that un-ignored `CLAUDE.md`/`.claude` left uncommitted); tnp_tamsa branch `TopHNT-Run3` created from `TopHNT` and pushed (`032efb7`: NanoV15 setup, ROOT 6.40 fit fixes, `checkFitStatus.py`, HcToWA configs, RooFit shape sources; ACLiC products and `.orig` ignored). User rule: the KNU scratch area erases untouched files, so needed files are pushed after each step.
- **/d0 slowness (17:00-18:00):** builds stuck in `rootcling` on NFS waits (other users' heavy I/O on /d0, same server `cluster254` for all nodes). A second build started in the same build directory while an interrupted one still ran (`could not delete .../libHcToWA_rdict.pcm`). Rule: one build at a time on knu1 (`hcto_prod/build_once.sh`).
- **Local compile check** (`scripts/sknano_check_build.sh`): environment `~/micromamba/envs/SKNanoCheck` = exact mirror of the KNU Nano environment (`config/env/sknano_Nano_knu_explicit.txt`, 432 packages: ROOT 6.40.02, GCC 13.3, correctionlib 2.6.4); clone `~/Sync/workspace/SKNanoAnalyzer_Run3` (branch HcToWA_Run3); build, install and externals in `~/.cache/sknano_check` (libtorch 2.9.0.dev20250630+cpu as on KNU, RoccoR sources copied from KNU, LHAPDF 6.5.5 built locally without PDF sets). Clean build 108 s, incremental 16 s. The libraries used by the jobs are still built on knu1 (KNU environment paths).

## 2026-11-27 (knu1 schedd stalls: "SECMAN:2007:Read failure during security negotiation")

- **Symptom (from ~15:36):** every `condor_q` on knu1 fails after 20 s with `SECMAN:2007:Read failure during security negotiation`: the client timeout, not an authentication problem; the schedd (state `Ds`, uninterruptible I/O wait) does not answer. Started right after another user submitted ~2700-job clusters; at the same time two of my processes were stuck in NFS waits on `/d0` (a stray full-tree `find` and an `rm -rf`), killed. Cause not visible without root. No effect on the running jobs (DAGMan catches up).
- **Lessons:** a stopped local task does not stop its remote command (kill it on knu1 too); no full-tree `find` / mass `rm` on `/d0` while productions run; `pgrep -f` patterns must not match the calling shell.

## 2026-11-27 (cleanup of leftovers and test products, user)

- **User:** "Remove left artifacts. Also clean up the files that are not necessary anymore." and "Delete the superseded ones". Every removed path is listed in `hcto_prod/removed_2026-11-27_cleanup.txt`.
- **Removed:** /pnfs stage-out test skims and test output directories (`*_TriTest`, `*_ClosTest`, DiLepton test tags, `*_FRTest*`, `*_TrigTest`, `MuonTnPProducer/StageOutTest`); /d0 test run directories, test areas under `hcto_prod/`, test ROOT files of the TnP fit tests (accepted refits are in `tnp_tamsa/results`); superseded DiLepton productions `Run{DiMu,EMu,ZEE}_RunSyst` (proxy-SF, 2026-11-25) and `Run{DiMu,EMu}_RunSyst_TrigSF` (superseded by TrigDZ) on /pnfs and locally, after checking that no current production links into them.
- **Kept** then: module and file backups (`hcto_prod/module_pre_*`, `*.orig`, `*.pre_*`; (removed 2026-11-30; git history 806436c), except `module_pre_trigsf`, `module_pre_trilep_v2`), the production run directories, the TnP ntuples and results, the earlier-analysis areas (`/d0/scratch/choij/BackUps`, `SKNanoOutput/{PromptAnalyzer,MatrixAnalyzer,GetEffLumi}`), `*_LepIDSF` (the TrigSF / TrigDZ data files link to it), `RunDiMu/RunEMu_RunSyst_TrigDZ`, `RunZEE_RunSyst_TrigSF` (current, `DiLepton/python/plot.py`).

## 2026-11-27 (skim rescue: environment of the post-processing; 3 FakeRate data nodes)

- **Finding:** SKNano submits the outer DAG with `include_env` = every environment variable and the post-processing jobs use `getenv`; `condor_submit_dag -update_submit` without `-include_env` passes only DAGMan's default list (`SKNANO_PYTHON`, `SKNANO_SKIM_METADATA_DIR` missing). Fix: `hcto_prod/resubmit_rescue2.sh` (sources `setup.sh`, sets the `submit_skims.sh` variables, resubmits with `-update_submit -include_env <all variables except the Telegram secrets>`).
- **3 Skim_FakeRate data nodes** (EGamma0 F tree_125, EGamma0 I tree_78, EGamma1 F tree_33) staged out complete trees (RNTuple entries = selected count 19297, 10443, 18097; `skim/nEvents` = input events) but failed copying `.performance.json`; retries refused to overwrite. **Decided (user): accept the 3 trees** (marked `DONE` in `dagfile.dag.rescue002`).
- **Done (07:48):** all four skim DAGs status 0; all 155 post-processing nodes wrote their skim JSON (`HcToWA_Analyzers/data/Skim/2024/Skim_*.json`); the 16653 trees listed are exactly the `tree_*.root` files of their /pnfs directories.
- **Decided (user): stage-out hardened** (`scripts/sknano_stageout.sh`): up to 3 copy attempts; after a failed xrdcp, a destination with the size and adler32 of the source counts as copied; an existing destination is accepted only with the same size and adler32 (before: same size), otherwise not overwritten; the result is checked over xrootd (`xrdfs stat`) instead of the NFS mount; each failure is logged with its step. `templates/run.sh`: a failed copy of a side file (`.errors.summary.json`, `.performance.json`) is a warning, the output tree must still be copied. Tested on dCache. Applies to new runs (run directories snapshot the scripts); merge and move templates unchanged (provenance copies stay fatal).

## 2026-11-26 (skims finished with failures: schema mismatch in data, partial uploads in MC)

- **Data (status 6):** the skim `Snapshot` aborts with `Fatal: fOnDiskId != kInvalidDescriptorId` (`RFieldBase::ConnectPageSource`). Cause: the column list is `GetColumnNames()` of the multi-file input, i.e. the first file's schema, and the L1 menu changes within an era, so later files of a job lack some fields (all `L1_*` and a few test HLT paths). Every trigger used by the analysis and the 8 dimuon-path L1 seeds are present in all files. The bug is in SKNano's original code too. Scripts `hcto_prod/skim_debug/{fields,fields2}.py`.
- **MC (19 nodes):** an earlier attempt left a file at the final /pnfs path; the retry produced a file of another size (skims are not byte-reproducible) and the stage-out refuses to overwrite. 12 complete, 7 partial uploads (`hcto_prod/skim_debug/mc_stale.txt`).
- **Decided (user):** (1) the skim Snapshot keeps only the columns present in all input files of the job (SKNano local patch `AnalyzerCoreOutput.cc`; the dropped columns are listed in the job log); (2)-(3) the 19 MC skim files and their side files deleted and regenerated: a one-off exception to "nothing under /pnfs is deleted" (list `hcto_prod/skim_debug/removed_2026-11-26.txt`); (4) `xrdcp --posc` tested on dCache (a killed copy leaves no file) and adopted in `scripts/sknano_stageout.sh`.
- **Rescue method:** `condor_submit_dag -update_submit finaldag.dag` in each `dags/` (not SKNano's suggested `-force`, which reruns everything): only failed nodes and the post-processing run. Jobs use the copies in their run directory (`lib/`, `source_snapshot/scripts/`), so patched libraries and scripts were copied there.

## 2026-11-26 (pool share; job order)

- **Found:** knu1 and knu use the same collectors (`cm01/cm02.knu.ac.kr`) and the same accounting user (`cms.choij@knu.ac.kr`, priority factor 10000). Fair share is per user (about 430 running slots with the pool full); submitting from a second schedd does not add slots.
- **Decided (user): keep the order as queued.** The DiLepton trigger-SF production (MC) runs first, then the skims. No `condor_prio` changes, nothing moved to knu.

## 2026-11-26 (skims submitted; stale monitoring processes on knu1)

- **Decided (user):** submit the skims now, in parallel with the DiLepton trigger-SF work. `hcto_prod/submit_skims.sh`: Skim_TriLep data (MuonEG, Muon0/1) and MC (sample list of `submit_skim_trilep.sh`, 2026-11-24), Skim_FakeRate data (Muon0/1, EGamma0/1) and the 36 QCD-enriched samples (MuEnriched, EMEnriched, bcToE; 15 GeV to inf; the QCD HT samples are not in our RNTuples), `-n -20`, `--skimming_mode`, stage-out to `/pnfs/.../SKNanoSkim/2024/`. Prompt MC is not skimmed for the fake rates (F6). Outcome: 2026-11-27 (skim rescue).
- **Lesson:** orphaned `condor_history` loops from cut-off ssh commands stayed on knu1 (killed); remote monitoring commands are now wrapped in `timeout`.

## 2026-11-25 (login-node incident during the DiLepton ID-SF test)

- A one-file test ran over the full DYto2Mu 2J sample (6732 files) **on the knu1 login node** for about 10 minutes (an awk trim inside a quoted ssh command silently did nothing); killed. Fix: test jobs are trimmed by a script that refuses to run unless the trimmed macro has the requested number of files, and run on condor (`condor_run`).

## 2026-11-25 (SKNano stage-out to /pnfs)

- **Decided (user): condor jobs write on the worker's local disk and copy their outputs to /pnfs with xrdcp at the end** (stage-out), for every SKNano output. Reason: `/d0/scratch` is not for data files, and dCache over NFS is write-once (the skim writer reopens its output). Supersedes the /d0 staging + per-sample publish of 2026-11-24 (Skim_TriLep).
- **Local SKNano patches** (`/d0/scratch/choij/SKNanoAnalyzer`, uncommitted; originals (removed 2026-11-30; git history 806436c); hardened 2026-11-26 `--posc` and 2026-11-27 retries/adler32):
  - `scripts/sknano_stageout.sh LOCAL FINAL`: a FINAL under `/pnfs/knu.ac.kr/data/cms/` is written with `xrdcp --cksum adler32:source` to `root://cluster142.knu.ac.kr/`. Never overwrites. Other destinations: `cp`.
  - `templates/run.sh`: a job whose `SetOutfilePath` is on /pnfs gets it rewritten to `$_CONDOR_SCRATCH_DIR/sknano_stage/out/`, and stages out the file and its `.errors.summary.json` / `.performance.json` after a successful run.
  - `templates/hadd.sh`: merges into the node's scratch, stages out the target and its provenance. Per-job outputs of hadd runs stay in the run directory on /d0 until the merge, which deletes them (no deletion on /pnfs).
  - `--no-hadd` (`python/SKNano.py` jobProducer): each job's output path is the final sample directory; `templates/move.sh` only checks that outputs are there and stages out the provenance.
  - Skims (`python/SKNano.py`): written straight into `Skim_<name>_<sample>[/Period<X>]` (no `Temp_` directory, no `mv`/`rmdir` on /pnfs); the post-processing stages out the provenance and writes the skim JSON.
  - `templates/job_dict.py`, skim post-processing: `use_x509userproxy` for the analyzer, merge, move and post-processing jobs when an output path is on /pnfs.
  - `config/config.choij`: `SKNANO_OUTPUT` = `/pnfs/knu.ac.kr/data/cms/store/user/choij/SKNanoOutput`, `SKNANO_RUN{2,3}_NANOAODPATH` = `/pnfs/knu.ac.kr/data/cms/store/user/choij/SKNanoSkim/`.
  - Not covered: python analyzers (`run.python.sh`), `--merge-mode index`.
- **Tests** (flag `StageOutTest`): DiLepton (hadd), MuonTnPProducer (`--no-hadd`), Skim_TriLep MC and data: outputs and provenance on /pnfs, RNTuple entries = kept count, skim JSONs with /pnfs paths; DiLepton reads the MC skim back over xrootd (`SKNANO_INPUT_URL_MAP`). Test outputs removed 2026-11-27 (cleanup). `scripts/skim/publish_skims.py` obsolete.
- **SKNanoOutput moved from /d0 to /pnfs** (203 GB, 1445 files: MuonTnPProducer 126 GB, ElectronTnPProducer 77 GB, DiLepton 135 MB, GetEffLumi 22 MB): 24 condor jobs (`hcto_prod/pnfs_move/move_files.sh`), xrdcp to `root://cluster142.knu.ac.kr//store/user/choij/SKNanoOutput/` with adler32 checksum, size check, then the /d0 file removed; all exit 0. `/pnfs/.../SKNanoOutput/` also holds the user's earlier `MatrixAnalyzer` and `PromptAnalyzer` outputs (2026-08, 494 GB) and `sync_from_tamsa2.sh`, untouched. TnP RNTuple views link to /pnfs (863 files).

## 2026-11-25 (tnp_tamsa in NanoV15 reading RNTuples; storage rules)

- **User rules:** (1) no heavy work on login nodes (conversions, loops over production samples, fits over many bins go to condor); (2) `/d0/scratch` holds code, environments and configuration, not ROOT data files: SKNano outputs go to `/pnfs/knu.ac.kr/data/cms/store/user/choij/SKNanoOutput/` (second /pnfs exception, CLAUDE.md). The TTree conversion on knu1 (02:00-09:00) broke rule 1; it was stopped, and the partial TTrees (69 GB) deleted.
- **Decided (user): tnp_tamsa runs entirely in NanoV15 (ROOT 6.40) and reads the SKNano TnP RNTuples directly; no TTree conversion.** Changes in `/d0/scratch/choij/tnp_tamsa` (now branch `TopHNT-Run3`; originals (removed 2026-11-30; git history 806436c)):
  - `python/histUtils.py`: `makePassFailHistogramsRDF`, the default hist step: one RDataFrame pass over TTree or RNTuple input (dataset name `muon/Events` or the RNTuple key `muon_Events`), per (config, histogram type) a TH2D (bin index x mass) plus an unweighted twin; per-bin TH1Ds cut out with statistics recomputed from the bins and the entry count from the twin. Binning through the config's own `find_bin` (gap-skipping subclass included); weight checks as the loop (0, > 1e10, NaN, inf skipped; maxweight clamp); `abs` -> `std::abs`. The original loop is `makePassFailHistogramsLoop` (`TNP_HIST_BACKEND=loop`). Sample directories are listed with `find -L` (symlink views). Bug found in validation: the JIT replaced the column name `weight` inside a helper called `tnprdf::weight`; helpers renamed `tnp_*__`.
  - `python/fitUtils.py`: outside CMSSW, loads `etc/RooCMSShape/RooCMSShape_cc.so`, an ACLiC build of the CMSSW_13_3_1 `PhysicsTools/TagAndProbe` RooCMSShape (header and source in one file, unchanged code).
  - `setup.sh`: NanoV15 by default; `TNP_ENV=cmssw` gives the original CMSSW_13_3_1 environment. `TNP_BASE` from its own location and `SHELL=/bin/bash` (`condor_run` writes its wrapper with `$SHELL`; no zsh on the workers; 2026-11-24).
- **Validation of the hist step** (condor; `hcto_prod/tnp_val/`): all 7 configs of `HcToWA_{Muon,Electron}_2024.py` with all their histogram sets on one production file per sample (Muon0 H 4684 pairs, DYto2Mu 4J 58288, EGamma0 H 1907, DYto2E 2J 29763): CMSSW loop on TTrees vs NanoV15 RDF on the same TTrees vs NanoV15 RDF on the original RNTuples: 18 files, 23046 histograms, bin contents, errors and entries identical, effective entries to 8e-15. Time on these small files: loop 116 s, RDF 59-69 s (JIT-dominated).
- **Validation of the fits** (CMSSW 6.26 vs NanoV15 6.40, same test configs and test TTrees, `config/HcToWA_val_fit.py`, outputs `/d0/scratch/choij/TnP/2024/validation/fit_{cmssw,nanov15,nanov15_legacy}`):
  - With the ROOT 6.40 default RooFit backend ("cpu"), the efficiencies were higher than with 6.26 in every bin, data and simulation alike: +0.002 to +0.003 (muon test config: SF up to +0.0025 nominal, +0.0049 in s1m0). Cause, found on bin 0 (data, sim): the new backend returns the yields of an extended fit in a sub-range as the yields inside that range (sim: nSigP 88304, vs the histogram integral in [70,110] of 88299), while tnp_tamsa treats them as yields over `hist_range` and multiplies by the signal fraction in the fit range; with the legacy backend the yields are over the full range (89893) as with 6.26 (89898). Refit of bin 0: data 0.887573 (6.26), 0.889856 (6.40 cpu), 0.887460 (6.40 legacy); sim 0.907982 / 0.909893 / 0.907990.
  - `fitUtils.py`: `EvalBackend("legacy")` on every `fitTo` outside CMSSW (override with `TNP_ROOFIT_BACKEND`).
  - Uncertainties: on sim bin 0, 6.26 gives +-0.0060 against +-0.0011 with 6.40 (either backend) and +-0.0011 for the cut-and-count efficiency on the same histograms; the 6.26 fail fit has its background yield at the lower bound (nBkgF 0.55 +- 2281), which inflates the nSigF error (670 vs 117). Non-zero fit status: 6 / 104 fits with 6.26, 2 / 104 with 6.40.
  - Full rerun of the three test configs with the legacy backend (`fit_nanov15_legacy`): 100 of 104 fits agree with 6.26 to 1e-5 - 1e-4 (all simulation fits, all muon variations except two). Four fits differ by 0.0007-0.0046 (0.1-1.1 sigma of the fit), all with status 0 in both versions, same pass-side results, and a different signal/background split of a low-statistics fail fit (e.g. muon bin 2 s0m0: nBkgF 3 vs 21), with both signs: local minima, not a bias. Accepted (NanoV15 with the legacy backend for production).
- **Fit-status check (tnp_tamsa `python/checkFitStatus.py`, rewritten in place at the user's request; original (removed 2026-11-30; git history 806436c)).** The earlier script read yields named `numSignalPass/numSignalFail`, which `fitUtils` does not write (`nSigP/nSigF`), so every efficiency was 0 and its systematic-vs-nominal check never fired; its printed thresholds (0.05/0.1) differed from the applied ones (0.01/0.03); status 3 (not converged) was accepted for systematics and sim, `covQual` and parameters at limits were not checked. Nothing else in tnp_tamsa filters on the fit status (`fitUtils` retries a fit up to 5 times from the last minimum and enlarges the error of a non-zero-status fit; `--step sum` uses every fit), and `submitRefitJobs.py` reruns the identical fit (its set/member parsing for indices >= 10 also fixed). The new check reads the efficiencies tnp_tamsa reports (bin canvas) and the RooFitResults:
  - refit list: a yield at its upper limit; a signal-yield error above 3 x sqrt(nSig) (data: sqrt(nSig + nBkg)); |member - s0m0| > 0.01 (sim) / 0.03 (data), except sim members with a truth check (fit-range variations change the sim efficiency); sim fit vs the gen-matched count of its member > 0.01; missing bins; NaN efficiencies reported. Status / covQual rule: default `--policy pathologies` (user decision, `LOG_ObjectID.md` 2026-11-25); `--policy strict` (status 0 and covQual 3 for every fit) and `--policy original` (old status rule) remain options.
  - warnings: yields at the lower limit, shape parameters at a limit (RooCMSShape turn-on at 80 and template smearing at 0.1 in most bins: the fit window does not constrain them), data |fit - count| > 0.10.
  - `fitUtils.py` gained `TNP_ROOFIT_OFFSET` (unset by default). Output format kept for `submitRefitJobs.py` (no stderr). On the validation results it flags exactly the known pathologies (CMSSW muon sim bin0 s0m0 nSigF 9321 +- 670, 6.9 x sqrt; CMSSW electron gap-test data bin0 nSigF 382 +- 60, 3.1 x; NanoV15 muon data bin1 s3m0 nBkgP at its upper limit).
- **Production fits** (`hcto_prod/tnp_prod/run_tnp_fits.sh`, all 7 configs, `--njob 100,20 --log`; configs read `/d0/scratch/choij/TnP/2024/rntuple/{muon,electron}/<sample>` = symlinks to /pnfs). Results in `tnp_tamsa/results/HcToWA_{Muon,Electron}_2024/<config>/` on /d0 (tnp_tamsa rewrites and deletes its files, which dCache does not allow); **decided (user):** after each config finishes and is checked, its results are copied with xrdcp to `/pnfs/knu.ac.kr/data/cms/store/user/choij/SKNanoOutput/TnP/2024/<config>/` and the /d0 copy is deleted; only the correctionlib SF JSON goes into the repository.
- **RNTuple sample views** `/d0/scratch/choij/TnP/2024/rntuple/{muon,electron}/<sample>/` (symlinks): pairs muon data 150.4M, DYto2Mu 4J 532.0M, 2J 322.0M; EGamma 83.9M, DYto2E 2J 180.3M, 4J 305.6M; every file has its RNTuple.

## 2026-11-25 (TnP production done)

- **TnP ntuples:** four DAGs (00:47-00:54), all exited 0 by 01:56 (MuonTnPProducer data 231 + MC 206 nodes, ElectronTnPProducer data 245 + MC 217 nodes). Run dirs `SKNanoRunlog/2026_11_25_{004734,004957}_MuonTnPProducer`, `2026_11_25_{005057,005319}_ElectronTnPProducer`. Outputs (RNTuple, per job): DYto2Mu 4J 70 GB (136 files), DYto2Mu 2J 43 GB, EGamma 8.4 GB, DYto2E 2J 26 GB, DYto2E 4J 43 GB.
- The TTree conversion: superseded by 2026-11-25 (tnp_tamsa in NanoV15 reading RNTuples): no conversion.

## 2026-11-25 (production order changed; skim patch; size explanation corrected)

- **User order:** remove the running skims, patch the skim code, run the TnP production and the ID measurement first, then skim. The running Skim_TriLep DAGs (clusters 2205644/2205645/2208044/2208045) were removed by cluster id and the 1.8 TB staging area `/d0/scratch/choij/SKNanoSkim/2024` deleted; nothing had reached `/pnfs`.
- **Correction of the 2026-11-24 size caveat (it was wrong).** The skim does list every object twice (`_collectionN_X` and the projected `Muon_pt` names), but the RNTuple writer stores identical pages once: RNTupleInspector gives 33.4 MB of compressed pages for the old column list and 17.7 MB without the `_collectionN` columns, while both files are 16.1 MB on disk (WZto3LNu `rntpl_000.root`, 5813 of 43740 events kept). The ~2.2x bytes per event against the input come from (i) selected events being larger, 10.9 kB vs 5.6 kB uncompressed on average (more objects, GenPart, TrigObj), and (ii) LZ4 level 1 in the skim vs ZSTD level 12 in the input (compression factor 3.6 vs 4.55). The same events with ZSTD level 5 take 0.71 of the LZ4-1 size.
- **Local framework patch** (`AnalyzerCoreOutput.cc`, original (removed 2026-11-30; git history 806436c)): the skim Snapshot drops columns starting with `_collection`, so the skim has the input's 1761 field names (no size gain, see above). Tests: values identical to the input over all 5813 events (sum of muon/electron/jet pT, nMuon, nJet); SKNano reads the skim back (Skim_TriLep on it keeps 5813 / 5813). **Decided (user): skim compression ZSTD level 5** (second hunk of the same local patch; analyzer outputs keep their LZ4-1). Test on the same WZ file: 1967 B/event, 0.71 of LZ4-1; values identical to the input (muon/electron/jet/GenPart pT sums, nMuon, nJet); SKNano reads it back (5813 / 5813); job time 54 s vs 52 s with LZ4-1.
- **TnP producers** patched (preselection on raw or corrected pT and mass; `LOG_ObjectID.md` 2026-11-25), tested on two files per sample, production resubmitted (entry above).

## 2026-11-24 (overnight production status, 23:40)

- Superseded by 2026-11-25 (production order changed): the first Skim_TriLep production was removed; the skims ran 2026-11-26/27 with stage-out.

## 2026-11-24 (tag-and-probe chain, phase 2.3)

- **Analyzers** `MuonTnPProducer`, `ElectronTnPProducer` in `HcToWA_Analyzers` (`include/HcToWA/*TnPProducer.h`, `src/*TnPProducer.cc`), registered in the module `CMakeLists.txt` and `LinkDef.hpp`; derive from `HcToWABase`; no framework change. Physics content in `LOG_ObjectID.md`.
  - Output: typed RNTuple `muon/Events` / `electron/Events` (key `muon_Events` / `electron_Events`) + `TnP/{cutflow,nTags,nProbeCandidates,nPairs}`. MC-only fields (weights, gen) are booked only for MC.
  - Muon flags not in `MuonView` (`isTracker`, `isGlobal`, `isStandalone`, `isPFcand`) are read from the generated `Muon_*` branch members; nPV from `PV_npvs` (as DiLepton).
- **Throughput** (interactive on knu1, inputs over xrootd, 10 files): event loop Muon0 93k ev/s, EGamma0 122k, DYto2Mu 4J 27k, DYto2E 2J 33k; ~25 s start-up per job; RSS < 1.1 GB. Output / input bytes: Muon0 0.5%, EGamma0 0.2%, DYto2Mu 4J 10%, DYto2E 2J 4.6%.
- **Production script** `/d0/scratch/choij/hcto_prod/submit_tnp.sh`: `submit` = four `SKNano.py --no-hadd` calls (data `-n -250`, MC `-n -100`), refuses to run while `Skim_TriLep` jobs are queued or the proxy has < 48 h. `--no-hadd` because one merged DYto2Mu 4J file would be ~75 GB; a directory is a valid tnp_tamsa sample.
- The RNTuple -> TTree conversion (`scripts/tnp/rntuple_to_ttree.py`) and the CMSSW_13_3_1 tnp_tamsa setup: superseded by 2026-11-25 (tnp_tamsa in NanoV15 reading RNTuples). The hist-step speed of the CMSSW python loop (1.4-1.8k entries/s per job) motivated the RDF hist step.

## 2026-11-24 (Skim_TriLep, phase 2.1)

- **Analyzer** `Skim_TriLep` in `HcToWA_Analyzers` (derives from `AnalyzerCore`, no corrections loaded): keeps the full input schema for events with >= 3 leptons with NanoAOD pT > 8 GeV (muons |eta| < 2.4, electrons |eta| < 2.5, no ID) and a leading lepton above 15 GeV. Port of the B2G-25-013 `Skim_TriLep.cc`, except electrons up to |eta| 2.5 (the old skim stopped at 2.4 while the analysis selects electrons to 2.5; the new skim is a superset). Uses `SnapshotSelectedInput` and `CurrentEntry()`.
- **Local framework patch** (`setup.sh`): `SKNANO_RUN{2,3}_NANOAODPATH` can be set from the user config (the tamsa default `/gv0/...` was applied after the override loop).
- **Final location (user): `/pnfs/knu.ac.kr/data/cms/store/user/choij/SKNanoSkim/`** (CLAUDE.md exception for this directory only). The /d0 staging + per-sample publish decided here is superseded by the stage-out of 2026-11-25. Skim metadata in `HcToWA_Analyzers/data/Skim/2024/` (`SKNANO_SKIM_METADATA_DIR` exported at submission; the post-processing jobs inherit it with `getenv = True`). Inputs as `Skim_TriLep_<sample>`.
- **Tests:** tZq one file: 6485 / 16000 events kept (41%), 41 s. Muon0 era F one file: 4596 / 46014 (10%), 25 s, output 23% of the input bytes. Re-running the skimmer on the skim output reads it back correctly (6485 / 6485).
- Size caveat (~2.3-2.5x the input per event, blamed on duplicated `_collectionN` columns): explanation superseded by 2026-11-25 (size explanation corrected).
- **Sample list** (`/d0/scratch/choij/hcto_prod/submit_skim_trilep.sh`, `-n -20`, reused by `submit_skims.sh`): data MuonEG, Muon0, Muon1 (all periods); MC = AN `tab:MCSampleListSR` (WZ, ZZ, ttW, ttZ x2, ttH, tZq, tHq, tHW, tWZ x3, VVV x4, ggH/VBF H->ZZ->4l, W+-H, ZH, TTTT, DY 2J x6, TTG x3, DYG x6) + TTLL/TTLJ powheg (nonprompt closure) + WZ amc@NLO (alternative) + the 23 signal points.

## 2026-11-24 (DiLepton production)

- First DiLepton production (`RunDiMu/RunEMu/RunZEE_RunSyst`, `-n -100`, all DAGs exit 0; outputs later moved to /pnfs and deleted 2026-11-27 as superseded by the TrigDZ / TrigSF productions). Two EMu nodes failed at startup opening `CMS_corrections/JME/.../jetid.json.gz` (transient worker file access) and passed on retry.
- Performance (TTLL, one file): 5.0k events/s with RunSyst, 8.7k without; ~25 s startup per job. Condor: memory mean 603 MB, max 733 MB; wall time mean 25 min, max 46 min.
- The era config reads every correction from the unpinned `latest` cvmfs snapshot (SKNano warns about this); this production used the snapshot of 2026-11-24. **Open:** pin the snapshot before the AN results.
- `Event::nPV()` is not set for data in SKNano 2.0; the analyzer fills nPV from `PV_npvs`.
- Tools: `/d0/scratch/choij/hcto_prod/` (submit, status, `verify_outputs.py`), `/d0/scratch/choij/hcto_test/` (ID scan, output inspection).

## 2026-11-24

- **Analysis environment `NanoV15`**: Python 3.14.10 and ROOT 6.40.02 (conda-forge), for our own scripts and post-processing. SKNano keeps its own `Nano` env (Python 3.12, pinned ABI set).
  - Local: `~/micromamba/envs/NanoV15`. KNU: `/d0/scratch/choij/micromamba_envs/envs/NanoV15` (`micromamba ... -r /d0/scratch/choij/micromamba_envs -n NanoV15`).
  - The conda packages (293 at the time; 307 in the lock of 2026-11-28) are identical except `_x86_64-microarch-level` (local v3, KNU v2, from the CPU at install time) and the matching `pythia8` builds. Keep v2 on KNU so that every worker can run it.
  - Pip, local only: `auth-get-sso-cookie`. Further packages are added when needed, on both sides (pip list `config/env/NanoV15_pip.txt`).
- **XSDB access**: `https://xsecdb-xsdb-official.app.cern.ch`, behind CERN SSO.
  - The Kerberos route works up to the login: `~/.cache/xsdb/krb5.conf` maps `cern.ch` to CERN.CH, the ticket is in a FILE cache (Fedora's KCM cache is not visible to the conda krb5), and `kinit choij@CERN.CH` succeeds.
  - It then stops at a post-broker-login page (probably 2FA), so `auth-get-sso-cookie` never gets the app's `_oauth2_proxy` cookie.
  - Scripted access needs the `_oauth2_proxy` cookie from a browser session (`~/.cache/xsdb/oauth2_proxy`, mode 600).
- **Submission node is knu1** (`cms01.knu.ac.kr`), per user. Each KNU login node has its own HTCondor schedd and its own `/tmp` (grid proxy). knu2's schedd is crowded (~4800 jobs). `/d0`, `/pnfs` and `/cvmfs` are shared by all of them.
- **SKNano 2.0 installed at KNU** in `/d0/scratch/choij/SKNanoAnalyzer`, upstream main @ 3240a4b, in container-less mode (user decision):
  - micromamba is at `/d0/scratch/choij/micromamba_bin` and the env root at `/d0/scratch/choij/micromamba_envs`;
  - `[SINGULARITY_IMAGE]` is empty;
  - an image was built by bootstrap (`/d0/scratch/choij/Image/Nano.sif`) and is unused;
  - ctest passes 7/7.
- **Local patches to SKNano**, uncommitted upstream, to go upstream (later patches: 2026-11-24 Skim_TriLep `setup.sh`, 2026-11-25 stage-out and skim `AnalyzerCoreOutput.cc`, 2026-11-26 common columns, 2026-11-27 stage-out retries; the framework patches were pushed with branch `HcToWA_Run3`, 2026-11-27 GitHub entry):
  1. `AnalyzerFramework/tests/CMakeLists.txt`: stray `)` from merge 539a503, which broke the CMake configure.
  2. `templates/job_dict.py`: no `+singularityimage` attribute when no image is set. KNU sets `SINGULARITY_IMAGE_EXPR = SingularityImage`, so an empty attribute makes workers vacate the job ("Singularity test failed").
  3. `SKNANO_INPUT_URL_MAP`:
     - `python/sample_paths.py` gets `input_url()`; `python/SKNano.py` applies it in both `AddFile` writers.
     - `setup.sh` reads the key.
     - `templates/job_dict.py` adds `use_x509userproxy`, and `templates/run.sh` sets `X509_CERT_DIR`.
     - Set in `config/config.choij` to `/pnfs/knu.ac.kr/data/cms=root://cluster142.knu.ac.kr/`.
- **Inputs are read over xrootd, not NFS.** Measured on workers, per file:

  | Access | 1 job | 20 jobs at once |
  |---|---|---|
  | `/pnfs` NFS | 3-10 s | 17-230 s |
  | xrootd | | 4-19 s |

  - dcap is unusable: the KNU guide calls it legacy and not recommended, and the conda ROOT has no plugin.
  - Requirements: a CMS proxy on knu1 (`voms-proxy-init --voms cms --valid 192:00`), renewed before it expires.
  - Benchmark scripts: `/d0/scratch/choij/SKNanoInput/bench/`.
- **Input view**: `scripts/input_view/build_input_view.py` builds `/d0/scratch/choij/SKNanoInput/NanoAODv15_RNTuple/2024/` (411,284 symlinks) from RNTuplizer's records, without listing `/pnfs`.
  - Data directories are renamed `crab_DATA_2024_<PD>_Run2024<X>_NANOv15[_v2|_recovery]` so SKNano's period glob `*_Run2024X_*` matches.
  - The signal outputs were regrouped by hand on 2026-11-16 into `RNTuple/TTToHcToWA_AToMuMu/<mp>/`, while RNTuplizer's records keep `RNTuple/<mp>/`. Rebuild with `--signal-root /pnfs/knu.ac.kr/data/cms/store/user/choij/RNTuple/TTToHcToWA_AToMuMu`.
- **Job sizing**: each job spends about 3.5 min starting up on a worker (inference: ROOT/Cling and the conda env paged over `/d0` NFS). Use about 100 files per job (`-n -100`).
  - `GetEffLumi` on TTLL_powheg (12,435 files, 125 jobs) took 8 min end to end.
- **Job generation is slow**: `SKNano.py` stats every input through the symlinks. A 131-sample submission runs longer than 10 min, so run it detached (`nohup setsid ... &`) with a log, never under a short `timeout`.
