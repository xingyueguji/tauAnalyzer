# CRAB3 config for running the TauNtuplizer over the 60 PRIVATE pO skim files.
#
# These skims live on CERN EOS (/eos/cms/store/group/phys_heavyions/abaty/...) and are
# NOT registered in DBS, so we feed CRAB an explicit file list via Data.userInputFiles.
# That mode forces: FileBased splitting, a self-chosen outputPrimaryDataset, publication=False.
#
# Run from the package dir:  src/TauAnalyzer/TauAnalyzer/
#   1) build the file list:  grep -oE '/store/group[^"]+\.root' python/runTauNtuplizer_cfg.py > crab/skim_filelist.txt
#   2) edit the <PLACEHOLDERS> below (at least outLFNDirBase username)
#   3) crab submit -c crab/crabConfig.py

from CRABClient.UserUtilities import config
config = config()

# ---------------------------------------------------------------------------
# GENERAL
# ---------------------------------------------------------------------------
config.General.requestName     = 'tauNtuple_pO_Stage2_v1'   # unique each submission; bump _v1 -> _v2 ...
config.General.workArea        = 'crab_projects'            # local folder CRAB writes the task into
config.General.transferOutputs = True                      # bring back tauNtuple.root
config.General.transferLogs    = True                      # bring back cmsRun/job logs

# ---------------------------------------------------------------------------
# JOBTYPE  -- run the EDAnalyzer through cmsRun
# ---------------------------------------------------------------------------
config.JobType.pluginName  = 'Analysis'
config.JobType.psetName    = 'python/runTauNtuplizer_cfg.py'  # path relative to where you run `crab submit`
config.JobType.outputFiles = ['tauNtuple.root']              # MUST match the TFileService fileName in the cfg
# config.JobType.maxMemoryMB      = 2500     # uncomment if jobs hit the memory limit
# config.JobType.maxJobRuntimeMin = 1315     # uncomment for long jobs (1315 min ~ 22 h)

# ---------------------------------------------------------------------------
# DATA  -- the private-file-list part
# ---------------------------------------------------------------------------
# LFN form, one per line (no /eos/cms, no "file:", no "root://"). Generate with the grep above.
config.Data.userInputFiles = [f.strip() for f in open('crab/skim_filelist.txt') if f.strip()]

config.Data.outputPrimaryDataset = 'TauFilteredLightIons_pO_Stage2'  # you name it (letters/digits/-/_)
config.Data.splitting    = 'FileBased'   # REQUIRED with userInputFiles
config.Data.unitsPerJob  = 1             # files per job; 60 files / 1 = 60 jobs (use 5 if files are tiny)
config.Data.publication  = False         # cannot/should not publish private skims to DBS
config.Data.ignoreLocality = True        # files have no DBS location; let jobs run anyway (read via AAA/xrootd)

config.Data.outLFNDirBase    = '/store/user/<YOUR_CERN_USERNAME>/tauNtuples'  # <-- EDIT: must be writable by you
config.Data.outputDatasetTag = 'tauNtuple_pO_Stage2_v1'

# ---------------------------------------------------------------------------
# SITE  -- the data is at CERN; keep jobs there
# ---------------------------------------------------------------------------
config.Site.storageSite = 'T2_CH_CERN'        # where outputs are staged out
config.Site.whitelist   = ['T2_CH_CERN']      # prefer running next to the input data
