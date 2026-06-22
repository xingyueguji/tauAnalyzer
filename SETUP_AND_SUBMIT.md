# TauNtuplizer — setup, compile, and submit guide

End-to-end recipe: push this package to GitHub → pull on lxplus → compile with
`scram` → smoke-test with `cmsRun` → run over all 60 pO skims (CRAB or HTCondor).

Verified against CMSSW_15_1_0 (`SCRAM_ARCH=el8_amd64_gcc12`), June 2026.

---

## 0. One-time prerequisites (do these once, ever)

You need all of these *before* any grid step works:

1. **CERN computing account** (lxplus login).
2. **CMS VO membership** — register at https://lcg-voms2.cern.ch:8443/voms/cms/ .
3. **A grid certificate** installed in your browser, exported, and placed in
   `~/.globus/usercert.pem` + `~/.globus/userkey.pem` on lxplus
   (`chmod 400 userkey.pem`). This is what `voms-proxy-init` uses.
4. **Write area on EOS**: `/store/user/<your-cern-username>/` — created automatically
   for CMS members; this is where CRAB stages outputs.

If `voms-proxy-init --voms cms` succeeds, you're good. **A bad/missing grid cert or a
wrong `outLFNDirBase` username is the single most common first-timer failure** (jobs run
but stage-out silently fails).

---

## 1. Push to GitHub (from your Mac)

The trick that avoids directory-nesting pain on lxplus: **make the GitHub repo root equal
to the package contents** (this folder, with `plugins/` and `python/` at the top level).

```bash
cd "/Users/zhenghuang/taucode/TauAnalyzer/TauAnalyzer"
git init -b main
git add .gitignore plugins/ python/ crab/ SETUP_AND_SUBMIT.md
git status            # sanity: TauNtuplizer.cc, BuildFile.xml, the cfg, crab/, .gitignore
git commit -m "TauNtuplizer EDAnalyzer: taus + MET (T1/raw/PUPPI) + muons + vertices"
```

Create the empty repo, then push. **Method A** (needs `brew install gh` once):

```bash
gh repo create TauAnalyzer --public --source=. --remote=origin --push
```

**Method B** (no install): create an empty repo at https://github.com/new named
`TauAnalyzer` (do *not* add README/.gitignore/license), then:

```bash
git remote add origin https://github.com/<your-user>/TauAnalyzer.git
git push -u origin main
```

> HTTPS push asks for a password → paste a Personal Access Token (GitHub Settings →
> Developer settings → tokens, `repo` scope), not your account password.

---

## 2. Set up CMSSW on lxplus and compile

```bash
ssh <your-cern-user>@lxplus.cern.ch     # lxplus.cern.ch == lxplus9 (AlmaLinux 9)
cmssw-el8                               # REQUIRED: CMSSW_15_1_0 is an el8 release; enter the el8 container

export SCRAM_ARCH=el8_amd64_gcc12
source /cvmfs/cms.cern.ch/cmsset_default.sh
cd ~                                    # or /afs/cern.ch/work/<u>/<user> for more quota
cmsrel CMSSW_15_1_0
cd CMSSW_15_1_0/src
cmsenv                                  # run this in EVERY fresh shell

# Clone the package into the canonical Subsystem/Package path:
mkdir -p TauAnalyzer
git clone https://github.com/<your-user>/TauAnalyzer.git TauAnalyzer/TauAnalyzer

ls TauAnalyzer/TauAnalyzer              # MUST show: plugins  python  crab  ...
# If you see TauAnalyzer/TauAnalyzer/TauAnalyzer you double-nested: rm -rf and re-clone as above.

scram b -j8                             # builds + registers the TauNtuplizer plugin
```

A clean build ends with no errors. Re-run `scram b -j8` after any code change
(`scram b clean && scram b -j8` if you edit `BuildFile.xml`).

> Why the `TauAnalyzer/TauAnalyzer` nesting is mandatory: `scram` only compiles packages
> that sit at exactly `$CMSSW_BASE/src/<Subsystem>/<Package>`. Anything shallower/deeper is
> silently ignored.

---

## 3. Smoke test (10 events, one file)

The committed cfg runs all events over all 60 files, so don't run it raw. Use a throwaway
wrapper that overrides events + input:

```bash
voms-proxy-init --voms cms --valid 192:00     # needed for EOS/xrootd reads

cat > /tmp/test10.py <<'PY'
from TauAnalyzer.TauAnalyzer.runTauNtuplizer_cfg import process
import FWCore.ParameterSet.Config as cms
process.maxEvents.input = 10
process.source.fileNames = cms.untracked.vstring(
  "root://eoscms.cern.ch//eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics0/TauFilter_IonPhysics0_pT18_pO_Stage2DeepTauFilter/260421_013424/0000/filteredMiniAOD_Stage2_1.root"
)
PY
cmsRun /tmp/test10.py

ls -lh tauNtuple.root
root -l -b -q -e 'TFile f("tauNtuple.root"); ((TTree*)f.Get("Events"))->Print();'
```

(The `from TauAnalyzer.TauAnalyzer...import process` line resolves only after `scram b`
+ `cmsenv`. If the `file:/eos/...` form in the committed cfg isn't readable inside the
container, use the `root://eoscms.cern.ch//eos/cms/...` form shown above.)

---

## 4. Run over all 60 files

You have two options. **CRAB** is what you asked for and scales to the grid. **HTCondor on
lxplus** is simpler and is what most people actually use for a one-off private skim like
this (the files are small and already at CERN). Both are below — pick one.

### Option A — CRAB  (`crab/crabConfig.py` is ready in this repo)

```bash
cd $CMSSW_BASE/src/TauAnalyzer/TauAnalyzer      # run crab from the package dir
source /cvmfs/cms.cern.ch/common/crab-setup.sh  # provides the `crab` command
voms-proxy-init --rfc --voms cms --valid 192:00

# 1) build the LFN file list straight from the committed cfg (strips file:/eos/cms):
grep -oE '/store/group[^"]+\.root' python/runTauNtuplizer_cfg.py > crab/skim_filelist.txt
wc -l crab/skim_filelist.txt                    # expect 60

# 2) EDIT crab/crabConfig.py: set outLFNDirBase to /store/user/<your-cern-username>/tauNtuples

# 3) submit, then monitor:
crab submit -c crab/crabConfig.py
crab status -d crab_projects/crab_tauNtuple_pO_Stage2_v1
crab resubmit -d crab_projects/crab_tauNtuple_pO_Stage2_v1   # if some jobs failed

# 4) retrieve + merge:
crab getoutput -d crab_projects/crab_tauNtuple_pO_Stage2_v1
hadd tauNtuple_merged.root crab_projects/crab_tauNtuple_pO_Stage2_v1/results/tauNtuple_*.root
```

CRAB overwrites `process.source.fileNames` per job, so the 60 hardcoded paths in the cfg
are ignored — no need to edit them out. Key CRAB facts for this private-file case are
documented inline in `crab/crabConfig.py`.

### Option B — HTCondor on lxplus  (simpler, recommended for a first pass)

This needs a 4-line VarParsing block in the cfg so each job can take its file/output on the
command line. Add to the **bottom** of `python/runTauNtuplizer_cfg.py` (commit it — it's
backward compatible: with no CLI args it keeps the existing 60-file behavior only if you
guard it, so simplest is to let CLI args override):

```python
from FWCore.ParameterSet.VarParsing import VarParsing
opts = VarParsing('analysis'); opts.parseArguments()
if opts.inputFiles:
    process.source.fileNames = cms.untracked.vstring(opts.inputFiles)
if opts.outputFile:
    process.TFileService.fileName = cms.string(opts.outputFile)
```

Then:

```bash
mkdir -p ~/tauNtuple_condor/{out,log}; cd ~/tauNtuple_condor
# xrootd-PFN file list (keeps /eos/cms, adds the CERN redirector):
grep -oE '/store/group[^"]+\.root' $CMSSW_BASE/src/TauAnalyzer/TauAnalyzer/python/runTauNtuplizer_cfg.py \
  | sed 's#^#root://eoscms.cern.ch//eos/cms#' > skim_filelist.txt
wc -l skim_filelist.txt    # expect 60

cat > run.sh <<'SH'
#!/bin/bash
set -e
cd ~/CMSSW_15_1_0/src && eval `scram runtime -sh`
cd ~/tauNtuple_condor
cmsRun $CMSSW_BASE/src/TauAnalyzer/TauAnalyzer/python/runTauNtuplizer_cfg.py \
       inputFiles=$1 outputFile=out/tauNtuple_$2.root
SH
chmod +x run.sh

cat > submit.sub <<'SUB'
executable        = run.sh
arguments         = $(infile) $(Process)
output            = log/job_$(Process).out
error             = log/job_$(Process).err
log               = log/job_$(Process).log
+JobFlavour       = "longlunch"
use_x509userproxy = true
request_memory    = 2000
queue infile from skim_filelist.txt
SUB

voms-proxy-init --voms cms --valid 192:00
condor_submit submit.sub
condor_q                                     # watch
hadd tauNtuple_merged.root out/tauNtuple_*.root
```

Outputs land directly in `~/tauNtuple_condor/out/` — no stage-out, no DBS, no
`outLFNDirBase`. That's why it's the easier starting point.

---

## Quick reference: branches added in this version

`met_pt/phi/sumEt` (Type-1 PF MET), `met_raw_pt/phi` (uncorrected PF MET),
`met_puppi_pt/phi/sumEt` (PUPPI MET), `tau_mT` (per-tau transverse mass vs. MET),
`mu_*` (muons for Z→μτ tag-and-probe / muon veto), `nVtx`/`pv_z` (event activity),
`run`/`lumi`/`event`. All `tauID()` calls are now guarded by `isTauIDAvailable()`.
