#!/bin/bash
# TriLepton SR production with the ParticleNet object fields (user 2026-12-01: "prepare the trees" for the scoring):
# SKNano HcToWA_Run3 1114328 (object fields since bcb270f; validated identical to bcb270f for every existing field and
# histogram, LOG_Computing 2026-11-30; 1114328 changes e e mu only). Same flags as the final production
# (Run1E2Mu_Run3Mu_SRTree_RunSyst_BTagEffHists_HcToWABTagEff) + label HcToWAObj; full precision (no QuantObj).
#   /pnfs/.../SKNanoOutput/TriLepton/Run1E2Mu_Run3Mu_SRTree_RunSyst_BTagEffHists_HcToWAObj/2024/
# Run detached on knu1: nohup setsid bash submit_srobj.sh > submit_srobj.out 2>&1 < /dev/null &
cd /d0/scratch/choij/SKNanoAnalyzer && source setup.sh >/dev/null 2>&1
export SKNANO_SKIM_METADATA_DIR=/d0/scratch/choij/SKNanoAnalyzer/HcToWA_Analyzers/data/Skim
export X509_CERT_DIR=/cvmfs/grid.cern.ch/etc/grid-security/certificates
echo "== $(date) $(git log --oneline -1)"
echo "proxy hours left: $(( $(voms-proxy-info -timeleft) / 3600 ))"
grep -q BindObjectFields HcToWA_Analyzers/src/TriLepton.cc || { echo "build without object fields"; exit 1; }
cd /d0/scratch/choij/hcto_prod
FLAGS=Run1E2Mu,Run3Mu,SRTree,RunSyst,BTagEffHists,HcToWAObj
SKNano.py -a TriLepton -i Skim_TriLep_MuonEG,Skim_TriLep_Muon0,Skim_TriLep_Muon1 -n -100 -e 2024 --userflags $FLAGS > srobj_data.log 2>&1; echo DATA_RC=$?
MC=$(grep -o "SKNano.py -a TriLepton -i Skim_TriLep_DYGto2LG[^ ]*" submit_srtree_pre.sh | sed 's/.* -i //')
echo "MC samples: $(echo $MC | tr ',' '\n' | wc -l)"
SKNano.py -a TriLepton -i $MC -n -100 -e 2024 --userflags $FLAGS > srobj_mc.log 2>&1; echo MC_RC=$?
echo SUBMITTED $(date)
