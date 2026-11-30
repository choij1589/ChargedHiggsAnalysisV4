#!/bin/bash
# Validation of the optimized HcToWA analyzers (ChargedHiggsAnalysisV4 scripts/validation/README.md, PLAN_Optimization):
# reference build bcb270f (REF, label ValRef) vs HcToWA_Run3 HEAD (NEW, label ValNew; + ValNewQ = QuantObj,
# + ValNewHadd = default merge of WZ), same inputs and job splits.
#   bash submit_val.sh all    # REF: checkout bcb270f, build, generate/submit; then NEW: checkout HcToWA_Run3, build, same
# Run detached on knu1: nohup setsid bash submit_val.sh all > submit_val.out 2>&1 < /dev/null &
# Each run directory has its own copy of the install and a source snapshot (SKNano.py), so the NEW build starts once
# every REF SKNano.py call has returned; trimmed test jobs (condor_run) keep running in the background.
# Skimmed inputs: full samples, SKNano.py submission with --no-hadd. Unskimmed (DiLepton, MeasTrigEff, prompt
# MeasFakeRate, TnP): --no_exec --no-hadd, job 1 trimmed to K files (fr_test/trim.py), condor_run.
# Outputs on /pnfs/.../SKNanoOutput/<Analyzer>/<flags>/2024/<sample>/hists_<i>.root (+ .performance.json).
# no set -u: setup.sh reads unset variables
K=3
SK=/d0/scratch/choij/SKNanoAnalyzer
PROD=/d0/scratch/choij/hcto_prod
VAL=$PROD/val
TRIM=$PROD/fr_test/trim.py
mkdir -p $VAL

setup() {
    cd $SK && source setup.sh >/dev/null 2>&1
    export SKNANO_SKIM_METADATA_DIR=$SK/HcToWA_Analyzers/data/Skim
    export X509_CERT_DIR=/cvmfs/grid.cern.ch/etc/grid-security/certificates
}

build() {  # $1 = commit or branch, $2 = tag
    cd $SK || exit 1
    git checkout -q "$1" || { echo "CHECKOUT $1 FAILED"; exit 1; }
    [ "$1" = HcToWA_Run3 ] && git pull -q --ff-only
    echo "== $(date) build $2 at $(git log --oneline -1)"
    setup
    ./scripts/build.sh > $PROD/build_val_$2.log 2>&1; rc=$?
    echo "BUILD_RC=$rc $(date)" >> $PROD/build_val_$2.log; echo "BUILD_$2_RC=$rc"
    [ $rc -eq 0 ] || exit 1
}

full() {  # analyzer, inputs, flags, [extra SKNano.py args]; full samples, submitted, outputs per job
    local a=$1 i=$2 f=$3; shift 3
    cd $VAL && SKNano.py -a $a -i "$i" -n -100 -e 2024 --userflags "$f" --no-hadd "$@" > full_${a}_${f//,/_}_$(echo "$i" | md5sum | cut -c1-6).log 2>&1
    echo "full $a [$i] $f $*: RC=$?"
}

trimmed() {  # analyzer, inputs, flags, n, [extra]; generate only, trim job 1 to K files, run it with condor_run
    local a=$1 i=$2 f=$3 n=$4; shift 4
    local tag=${a}_${f//,/_}
    cd $VAL && SKNano.py -a $a -i "$i" -n $n -e 2024 --userflags "$f" --no-hadd --no_exec "$@" > gen_${tag}_$(echo "$i$*" | md5sum | cut -c1-6).log 2>&1
    echo "gen $a [$i] $f $*: RC=$?"
    for d in $(ls -dt /d0/scratch/choij/SKNanoRunlog/*_${a}_${f//,/_}/2024/* 2>/dev/null); do
        [ -e $d/.val_started ] && continue
        touch $d/.val_started
        python3 $TRIM $d $K 0 || { echo "TRIM FAILED $d"; continue; }
        local s=$VAL/run_$(basename $(dirname $(dirname $d)))_$(basename $d).sh
        printf '#!/bin/bash\ncd %s && bash run.sh 1\n' $d > $s
        (SHELL=/bin/bash condor_run -a jobbatchname=val_${f##*,} -a x509userproxy=$(voms-proxy-info -path) bash $s > ${s%.sh}.log 2>&1; echo "condor_run $d rc=$?" >> $VAL/condor_run.status) &
    done
}

phase() {  # $1 = label (ValRef / ValNew)
    local L=$1
    local TRI_MC=Skim_TriLep_TTLL_powheg,Skim_TriLep_WZto3LNu,Skim_TriLep_DYto2Mu_2J_MLL50toInf,Skim_TriLep_TTToHcToWAToMuMu-MHc130_MA90,Skim_TriLep_tWZ_tlepWlep
    # TriLepton (skims)
    full TriLepton $TRI_MC Run1E2Mu,Run3Mu,SRTree,RunSyst,BTagEffHists,TrainTree,$L
    full TriLepton Skim_TriLep_MuonEG Run1E2Mu,Run3Mu,SRTree,RunSyst,BTagEffHists,$L -p G
    full TriLepton Skim_TriLep_Muon0 Run1E2Mu,Run3Mu,SRTree,RunSyst,BTagEffHists,$L -p G
    if [ $L = ValNew ]; then
        full TriLepton $TRI_MC Run1E2Mu,Run3Mu,SRTree,RunSyst,BTagEffHists,TrainTree,QuantObj,ValNewQ
        cd $VAL && SKNano.py -a TriLepton -i Skim_TriLep_WZto3LNu -n -100 -e 2024 \
            --userflags Run1E2Mu,Run3Mu,SRTree,RunSyst,BTagEffHists,TrainTree,ValNewHadd > full_TriLepton_hadd.log 2>&1
        echo "full TriLepton WZ default merge: RC=$?"
    fi
    # ClosFakeRate, MeasFakeRate (skims)
    full ClosFakeRate Skim_TriLep_TTLL_powheg,Skim_TriLep_TTLJ_powheg Run1E2Mu,Run3Mu,$L
    full MeasFakeRate Skim_FakeRate_Muon0 MeasMuFR,$L -p G
    full MeasFakeRate Skim_FakeRate_QCD_PT20to30_MuEnriched MeasMuFR,$L
    full MeasFakeRate Skim_FakeRate_EGamma0 MeasElFR,$L -p G
    full MeasFakeRate Skim_FakeRate_QCD_PT30to50_EMEnriched MeasElFR,$L
    # unskimmed: trimmed job 1
    trimmed MeasFakeRate DYto2Mu_2J_MLL50toInf,TTLL_powheg MeasMuFR,MeasElFR,$L -100
    trimmed DiLepton DYto2Mu_2J_MLL50toInf,TTLL_powheg,WZ_pythia RunDiMu,RunSyst,TrigDZ,$L -100
    trimmed DiLepton DYto2Mu_2J_MLL50toInf,TTLL_powheg,WZ_pythia RunEMu,RunSyst,TrigDZ,$L -100
    trimmed DiLepton DYto2E_2J_MLL50toInf,TTLL_powheg,WZ_pythia RunZEE,RunSyst,TrigSF,$L -100
    trimmed MeasTrigEff Muon0 MeasElLegs,MeasDblMuPair,$L -100 -p G
    trimmed MeasTrigEff EGamma0 MeasMuLegs,$L -100 -p G
    trimmed MeasTrigEff MuonEG MeasEMuPair,$L -100 -p G
    trimmed MeasTrigEff TTLL_powheg,DYto2Mu_2J_MLL50toInf MeasElLegs,MeasMuLegs,MeasDblMuPair,MeasEMuPair,$L -100
    trimmed MuonTnPProducer Muon0 $L -250 -p G
    trimmed MuonTnPProducer DYto2Mu_4J_MLL50toInf $L -100
    trimmed ElectronTnPProducer EGamma0 $L -250 -p G
    trimmed ElectronTnPProducer DYto2E_2J_MLL50toInf $L -100
    echo "== $(date) phase $L generated"
}

setup
left=$(( $(voms-proxy-info -timeleft 2>/dev/null || echo 0) / 3600 )); echo "proxy hours left: $left"
[ "$left" -ge 24 ] || { echo "PROXY: renew first"; exit 1; }
case "$1" in
    all)
        build bcb270f ref;  phase ValRef
        build HcToWA_Run3 new; phase ValNew ;;
    ref) build bcb270f ref; phase ValRef ;;
    new) build HcToWA_Run3 new; phase ValNew ;;
    *) echo "usage: $0 all|ref|new"; exit 1 ;;
esac
cd $SK && git checkout -q HcToWA_Run3 && echo "checkout back on $(git log --oneline -1)"
echo "ALL_GENERATED $(date); waiting for the condor_run test jobs"
wait
echo "VAL_TRIMMED_DONE $(date)"; sort $VAL/condor_run.status | awk '{print $NF}' | sort | uniq -c
