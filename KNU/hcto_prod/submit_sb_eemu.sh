#!/bin/bash
# SB_eemu production with the SR-style RNTuples (user 2026-11-30: full shape systematics in the SB fits).
# SKNano HcToWA_Run3 1114328: region TTZ renamed SB, SB_2E1MU_<lane> RNTuples (SRTree + RunSyst).
#   bash submit_sb_eemu.sh test   # pull + build, then 3-file condor_run tests (ttZ, DY 2J, MuonEG G)
#   bash submit_sb_eemu.sh prod   # Skim_TriLep_MuonEG + the 63 MC samples, flags below
# Output: /pnfs/.../SKNanoOutput/TriLepton/Run2E1Mu_SRTree_RunSyst_HcToWABTagEff/2024/ (test: ..._SBTest)
# Run detached on knu1: nohup setsid bash submit_sb_eemu.sh <phase> > submit_sb_eemu_<phase>.out 2>&1 < /dev/null &
SK=/d0/scratch/choij/SKNanoAnalyzer
P=/d0/scratch/choij/hcto_prod
cd $SK && source setup.sh >/dev/null 2>&1
export SKNANO_SKIM_METADATA_DIR=$SK/HcToWA_Analyzers/data/Skim
export X509_CERT_DIR=/cvmfs/grid.cern.ch/etc/grid-security/certificates
echo "proxy hours left: $(( $(voms-proxy-info -timeleft) / 3600 ))"
FLAGS=Run2E1Mu,SRTree,RunSyst,HcToWABTagEff
case "$1" in
test)
    git pull -q --ff-only || { echo PULL FAILED; exit 1; }
    echo "== $(date) build $(git log --oneline -1)"
    ./scripts/build.sh > $P/build_sb_eemu.log 2>&1; rc=$?; echo "BUILD_RC=$rc"; [ $rc -eq 0 ] || exit 1
    grep -q TreeRegion HcToWA_Analyzers/include/HcToWA/TriLepton.h || { echo "old build"; exit 1; }
    mkdir -p $P/sb_test && cd $P/sb_test
    SKNano.py -a TriLepton -i Skim_TriLep_ttZtoLL_MLL50toInf,Skim_TriLep_DYto2E_2J_MLL50toInf -n -100 -e 2024 \
        --userflags Run2E1Mu,SRTree,RunSyst,SBTest --no-hadd --no_exec > gen_mc.log 2>&1; echo gen_mc=$?
    SKNano.py -a TriLepton -i Skim_TriLep_MuonEG -p G -n -100 -e 2024 \
        --userflags Run2E1Mu,SRTree,RunSyst,SBTest --no-hadd --no_exec > gen_data.log 2>&1; echo gen_data=$?
    i=0; pids=""
    for d in $(ls -d /d0/scratch/choij/SKNanoRunlog/*_TriLepton_Run2E1Mu_SRTree_RunSyst_SBTest/2024/*); do
        i=$((i+1)); python3 $P/fr_test/trim.py $d 3 0
        printf '#!/bin/bash\ncd %s && bash run.sh 1\n' $d > run_$i.sh
        SHELL=/bin/bash condor_run -a jobbatchname=sbtest -a x509userproxy=$(voms-proxy-info -path) bash $PWD/run_$i.sh > run_$i.log 2>&1 &
        pids="$pids $!"
    done
    for p in $pids; do wait $p; echo "job rc=$?"; done
    echo SB_TEST_DONE $(date) ;;
prod)
    cd $P
    SKNano.py -a TriLepton -i Skim_TriLep_MuonEG -n -100 -e 2024 --userflags $FLAGS > sb_eemu_data.log 2>&1; echo DATA_RC=$?
    MC=$(grep -o "SKNano.py -a TriLepton -i Skim_TriLep_DYGto2LG[^ ]*" submit_srtree_pre.sh | sed 's/.* -i //')
    SKNano.py -a TriLepton -i $MC -n -100 -e 2024 --userflags $FLAGS > sb_eemu_mc.log 2>&1; echo MC_RC=$?
    echo SUBMITTED $(date) ;;
*) echo "usage: $0 test|prod"; exit 1 ;;
esac
