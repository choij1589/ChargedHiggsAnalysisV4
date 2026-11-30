#!/bin/bash
# First TrainTree test (PLAN_ParticleNet step 1, P11; user 2026-11-29: first job after the KNU downtime, so the
# local ParticleNet work and the KNU jobs run concurrently).
# 1. pull HcToWA_Run3 (be6e21f or later: TrainTree, prescale field, e e mu regions) and build once;
# 2. TriLepton on the 38 class samples of ParticleNet/configs/classes.json (23 signal points, TTLL, TTLJ, six DY 2J,
#    WZ, ZZ, ttZ x2, ttW, ttH, tZq), flags Run1E2Mu,Run3Mu,TrainTree,TrainTest (TrainTest = label only), MC only.
#    TrainTreePrescale.yaml is all 1, so the output is the complete Train_<CH>: it sets the prescales
#    (scripts/validation/set_train_prescale.py) and is also the first training input (build_dataset.py --prescale
#    applies the same prescales offline).
# Output: /pnfs/knu.ac.kr/data/cms/store/user/choij/SKNanoOutput/TriLepton/Run1E2Mu_Run3Mu_TrainTree_TrainTest/2024/
# Run detached on knu1:  nohup setsid bash submit_train_test.sh > submit_train_test.out 2>&1 &
# no set -u: setup.sh reads unset variables (the shell exits silently while sourcing it)
LOG=/d0/scratch/choij/hcto_prod/build_train_test.log
cd /d0/scratch/choij/SKNanoAnalyzer || exit 1
echo "== $(date) git"; git status --short; git log --oneline -1
git fetch && git pull --ff-only || { echo "PULL FAILED: resolve the local changes first"; exit 1; }
git log --oneline -1
source setup.sh >/dev/null 2>&1
export SKNANO_SKIM_METADATA_DIR=/d0/scratch/choij/SKNanoAnalyzer/HcToWA_Analyzers/data/Skim
export X509_CERT_DIR=/cvmfs/grid.cern.ch/etc/grid-security/certificates
left=$(( $(voms-proxy-info -timeleft 2>/dev/null || echo 0) / 3600 ))
echo "proxy hours left: $left"
[ "$left" -ge 24 ] || { echo "PROXY: run voms-proxy-init --voms cms --valid 192:00 first"; exit 1; }
echo "== $(date) build"
./scripts/build.sh > $LOG 2>&1; rc=$?; echo "BUILD_RC=$rc $(date)" >> $LOG; echo "BUILD_RC=$rc"
[ $rc -eq 0 ] || exit 1
grep -q '"prescale"' HcToWA_Analyzers/src/TriLepton.cc || { echo "build without the Train prescale field"; exit 1; }

S="TTLL_powheg TTLJ_powheg DYto2E_2J_MLL10to50 DYto2E_2J_MLL50toInf DYto2Mu_2J_MLL10to50 DYto2Mu_2J_MLL50toInf"
S="$S DYto2Tau_2J_MLL10to50 DYto2Tau_2J_MLL50toInf WZto3LNu ZZto4L ttZtoLL_MLL50toInf ttZtoLL_MLL4to50 ttWtoLNu"
S="$S ttHtoNonbb_M125 tZq"
for ma in 15 20 25 30 35 40 45 50 55 60 65 70 75 80 85 90 95 100 105 110 115 120 125; do
    S="$S TTToHcToWAToMuMu-MHc130_MA$ma"
done
IN=$(for s in $S; do printf 'Skim_TriLep_%s,' "$s"; done); IN=${IN%,}
echo "samples: $(echo $S | wc -w)"
cd /d0/scratch/choij/hcto_prod
echo "== $(date) submit"
SKNano.py -a TriLepton -i "$IN" -n -100 -e 2024 --userflags Run1E2Mu,Run3Mu,TrainTree,TrainTest > train_test_mc.log 2>&1
echo "MC_RC=$? $(date)"
