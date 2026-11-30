#!/bin/bash
# TriLepton e e mu production (user 2026-11-30): ttZ CR (2E1MU/TTZ) and the e e mu conversion region (2E1MU/ZG),
# SKNano HcToWA_Run3 be6e21f (validated against bcb270f 2026-11-30; e mu mu / mu mu mu unchanged, so only e e mu runs).
# Data: Skim_TriLep_MuonEG (the only stream feeding e e mu); MC: the MC list of the final production.
# Flags Run2E1Mu + label HcToWABTagEff (the HcToWA b-tag map, as the final production):
#   /pnfs/.../SKNanoOutput/TriLepton/Run2E1Mu_HcToWABTagEff/2024/
# Run detached on knu1: nohup setsid bash submit_eemu.sh > submit_eemu.out 2>&1 < /dev/null &
cd /d0/scratch/choij/SKNanoAnalyzer && source setup.sh >/dev/null 2>&1
export SKNANO_SKIM_METADATA_DIR=/d0/scratch/choij/SKNanoAnalyzer/HcToWA_Analyzers/data/Skim
export X509_CERT_DIR=/cvmfs/grid.cern.ch/etc/grid-security/certificates
echo "== $(date) $(git log --oneline -1)"; git status --short
echo "proxy hours left: $(( $(voms-proxy-info -timeleft) / 3600 ))"
grep -q "Run2E1Mu" HcToWA_Analyzers/src/TriLepton.cc || { echo "build without Run2E1Mu"; exit 1; }
cd /d0/scratch/choij/hcto_prod
FLAGS=Run2E1Mu,HcToWABTagEff
SKNano.py -a TriLepton -i Skim_TriLep_MuonEG -n -100 -e 2024 --userflags $FLAGS > eemu_data.log 2>&1; echo DATA_RC=$?
MC=$(grep -o "SKNano.py -a TriLepton -i Skim_TriLep_DYGto2LG[^ ]*" submit_srtree_pre.sh | sed 's/.* -i //')
echo "MC samples: $(echo $MC | tr ',' '\n' | wc -l)"
SKNano.py -a TriLepton -i $MC -n -100 -e 2024 --userflags $FLAGS > eemu_mc.log 2>&1; echo MC_RC=$?
echo SUBMITTED $(date)
