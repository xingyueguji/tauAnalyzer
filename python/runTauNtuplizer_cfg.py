import FWCore.ParameterSet.Config as cms

process = cms.Process("TAUNTUPLE")

process.load("FWCore.MessageService.MessageLogger_cfi")

process.maxEvents = cms.untracked.PSet(
    input = cms.untracked.int32(-1)
)

process.source = cms.Source("PoolSource",
    fileNames = cms.untracked.vstring(
        "file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics0/TauFilter_IonPhysics0_pT18_pO_Stage2DeepTauFilter/260421_013424/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics10/TauFilter_IonPhysics10_pT18_pO_Stage2DeepTauFilter/260421_133701/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics11/TauFilter_IonPhysics11_pT18_pO_Stage2DeepTauFilter/260421_133713/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics12/TauFilter_IonPhysics12_pT18_pO_Stage2DeepTauFilter/260421_133724/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics13/TauFilter_IonPhysics13_pT18_pO_Stage2DeepTauFilter/260421_133736/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics14/TauFilter_IonPhysics14_pT18_pO_Stage2DeepTauFilter/260421_133747/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics15/TauFilter_IonPhysics15_pT18_pO_Stage2DeepTauFilter/260421_133758/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics16/TauFilter_IonPhysics16_pT18_pO_Stage2DeepTauFilter/260421_133809/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics17/TauFilter_IonPhysics17_pT18_pO_Stage2DeepTauFilter/260421_133821/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics18/TauFilter_IonPhysics18_pT18_pO_Stage2DeepTauFilter/260421_133832/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics19/TauFilter_IonPhysics19_pT18_pO_Stage2DeepTauFilter/260421_133844/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics1/TauFilter_IonPhysics1_pT18_pO_Stage2DeepTauFilter/260421_133516/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics20/TauFilter_IonPhysics20_pT18_pO_Stage2DeepTauFilter/260421_133856/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics21/TauFilter_IonPhysics21_pT18_pO_Stage2DeepTauFilter/260421_133910/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics22/TauFilter_IonPhysics22_pT18_pO_Stage2DeepTauFilter/260421_133923/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics23/TauFilter_IonPhysics23_pT18_pO_Stage2DeepTauFilter/260421_133935/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics24/TauFilter_IonPhysics24_pT18_pO_Stage2DeepTauFilter/260421_133947/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics25/TauFilter_IonPhysics25_pT18_pO_Stage2DeepTauFilter/260421_133959/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics26/TauFilter_IonPhysics26_pT18_pO_Stage2DeepTauFilter/260421_134011/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics27/TauFilter_IonPhysics27_pT18_pO_Stage2DeepTauFilter/260421_134024/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics28/TauFilter_IonPhysics28_pT18_pO_Stage2DeepTauFilter/260421_134036/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics29/TauFilter_IonPhysics29_pT18_pO_Stage2DeepTauFilter/260421_134048/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics2/TauFilter_IonPhysics2_pT18_pO_Stage2DeepTauFilter/260421_133528/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics30/TauFilter_IonPhysics30_pT18_pO_Stage2DeepTauFilter/260421_134059/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics31/TauFilter_IonPhysics31_pT18_pO_Stage2DeepTauFilter/260421_134111/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics32/TauFilter_IonPhysics32_pT18_pO_Stage2DeepTauFilter/260421_134123/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics33/TauFilter_IonPhysics33_pT18_pO_Stage2DeepTauFilter/260421_134135/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics34/TauFilter_IonPhysics34_pT18_pO_Stage2DeepTauFilter/260421_134146/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics35/TauFilter_IonPhysics35_pT18_pO_Stage2DeepTauFilter/260421_134157/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics36/TauFilter_IonPhysics36_pT18_pO_Stage2DeepTauFilter/260421_134211/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics37/TauFilter_IonPhysics37_pT18_pO_Stage2DeepTauFilter/260421_134223/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics38/TauFilter_IonPhysics38_pT18_pO_Stage2DeepTauFilter/260421_134234/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics39/TauFilter_IonPhysics39_pT18_pO_Stage2DeepTauFilter/260421_134247/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics3/TauFilter_IonPhysics3_pT18_pO_Stage2DeepTauFilter/260421_133539/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics40/TauFilter_IonPhysics40_pT18_pO_Stage2DeepTauFilter/260421_134258/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics41/TauFilter_IonPhysics41_pT18_pO_Stage2DeepTauFilter/260421_134310/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics42/TauFilter_IonPhysics42_pT18_pO_Stage2DeepTauFilter/260421_134321/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics43/TauFilter_IonPhysics43_pT18_pO_Stage2DeepTauFilter/260421_134332/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics44/TauFilter_IonPhysics44_pT18_pO_Stage2DeepTauFilter/260421_134343/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics45/TauFilter_IonPhysics45_pT18_pO_Stage2DeepTauFilter/260421_134354/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics46/TauFilter_IonPhysics46_pT18_pO_Stage2DeepTauFilter/260421_134406/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics47/TauFilter_IonPhysics47_pT18_pO_Stage2DeepTauFilter/260421_134418/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics48/TauFilter_IonPhysics48_pT18_pO_Stage2DeepTauFilter/260421_134429/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics49/TauFilter_IonPhysics49_pT18_pO_Stage2DeepTauFilter/260421_134440/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics4/TauFilter_IonPhysics4_pT18_pO_Stage2DeepTauFilter/260421_133552/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics50/TauFilter_IonPhysics50_pT18_pO_Stage2DeepTauFilter/260421_134455/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics51/TauFilter_IonPhysics51_pT18_pO_Stage2DeepTauFilter/260421_134506/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics52/TauFilter_IonPhysics52_pT18_pO_Stage2DeepTauFilter/260421_134518/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics53/TauFilter_IonPhysics53_pT18_pO_Stage2DeepTauFilter/260421_134529/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics54/TauFilter_IonPhysics54_pT18_pO_Stage2DeepTauFilter/260421_134542/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics55/TauFilter_IonPhysics55_pT18_pO_Stage2DeepTauFilter/260421_134555/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics56/TauFilter_IonPhysics56_pT18_pO_Stage2DeepTauFilter/260421_134606/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics57/TauFilter_IonPhysics57_pT18_pO_Stage2DeepTauFilter/260421_134618/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics58/TauFilter_IonPhysics58_pT18_pO_Stage2DeepTauFilter/260421_134630/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics59/TauFilter_IonPhysics59_pT18_pO_Stage2DeepTauFilter/260421_134641/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics5/TauFilter_IonPhysics5_pT18_pO_Stage2DeepTauFilter/260421_133603/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics6/TauFilter_IonPhysics6_pT18_pO_Stage2DeepTauFilter/260421_133615/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics7/TauFilter_IonPhysics7_pT18_pO_Stage2DeepTauFilter/260421_133627/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics8/TauFilter_IonPhysics8_pT18_pO_Stage2DeepTauFilter/260421_133639/0000/filteredMiniAOD_Stage2_1.root",
"file:/eos/cms/store/group/phys_heavyions/abaty/TauFilteredLightIons/pO_Stage2DeepTauFilter/IonPhysics9/TauFilter_IonPhysics9_pT18_pO_Stage2DeepTauFilter/260421_133650/0000/filteredMiniAOD_Stage2_1.root"
    )
)

# needed for TTree output
process.TFileService = cms.Service("TFileService",
    fileName = cms.string("tauNtuple.root")
)

process.tauNtuplizer = cms.EDAnalyzer("TauNtuplizer",
    taus      = cms.InputTag("slimmedTaus"),
    mets      = cms.InputTag("slimmedMETs"),       # Type-1 corrected PF MET (+ raw via uncorrectedPt)
    metsPuppi = cms.InputTag("slimmedMETsPuppi"),  # PUPPI MET
    muons     = cms.InputTag("slimmedMuons"),
    vertices  = cms.InputTag("offlineSlimmedPrimaryVertices"),
)

process.p = cms.Path(process.tauNtuplizer)
