#include <memory>
#include <vector>
#include <cmath>

#include "FWCore/Framework/interface/Frameworkfwd.h"
#include "FWCore/Framework/interface/one/EDAnalyzer.h"
#include "FWCore/Framework/interface/Event.h"

#include "FWCore/Framework/interface/MakerMacros.h"

#include "FWCore/ParameterSet/interface/ParameterSet.h"
#include "FWCore/Utilities/interface/InputTag.h"

#include "DataFormats/PatCandidates/interface/Tau.h"
#include "DataFormats/PatCandidates/interface/MET.h"
#include "DataFormats/PatCandidates/interface/Muon.h"
#include "DataFormats/VertexReco/interface/Vertex.h"
#include "DataFormats/VertexReco/interface/VertexFwd.h"
#include "DataFormats/Math/interface/deltaPhi.h"

#include "FWCore/ServiceRegistry/interface/Service.h"
#include "CommonTools/UtilAlgos/interface/TFileService.h"

#include "TTree.h"

class TauNtuplizer : public edm::one::EDAnalyzer<edm::one::SharedResources> {
public:
  explicit TauNtuplizer(const edm::ParameterSet&);
  ~TauNtuplizer() override = default;

private:
  void analyze(const edm::Event&, const edm::EventSetup&) override;

  // helper: safe tauID access (returns default if the ID is not in the file,
  // instead of throwing a cms::Exception and crashing the job)
  static float safeTauID(const pat::Tau& tau, const std::string& name, float def = -999.f) {
    return tau.isTauIDAvailable(name) ? tau.tauID(name) : def;
  }

  edm::EDGetTokenT<std::vector<pat::Tau>>    tauToken_;
  edm::EDGetTokenT<std::vector<pat::MET>>    metToken_;
  edm::EDGetTokenT<std::vector<pat::MET>>    metPuppiToken_;
  edm::EDGetTokenT<std::vector<pat::Muon>>   muonToken_;
  edm::EDGetTokenT<std::vector<reco::Vertex>> vtxToken_;

  TTree* tree_;

  // event id
  unsigned int       run_;
  unsigned int       lumi_;
  unsigned long long event_;

  // event-level
  int   nVtx_;
  float pv_z_;

  // MET (from slimmedMETs == Type-1 corrected PF MET by default)
  float met_pt_;
  float met_phi_;
  float met_sumEt_;
  // raw (uncorrected) PF MET, from the same slimmedMETs object
  float met_raw_pt_;
  float met_raw_phi_;
  // PUPPI MET, from slimmedMETsPuppi (down-weights pileup/UE per particle)
  float met_puppi_pt_;
  float met_puppi_phi_;
  float met_puppi_sumEt_;

  // muons (for an optional Z->mu+tau tag-and-probe leg)
  int                nMuon_;
  std::vector<float> mu_pt_;
  std::vector<float> mu_eta_;
  std::vector<float> mu_phi_;
  std::vector<int>   mu_charge_;
  std::vector<int>   mu_isLoose_;
  std::vector<int>   mu_isMedium_;
  std::vector<int>   mu_isTight_;
  std::vector<float> mu_pfRelIso04_;

  // taus
  int nTau_;
  std::vector<float> tau_pt_;
  std::vector<float> tau_eta_;
  std::vector<float> tau_phi_;
  std::vector<float> tau_mass_;
  std::vector<int>   tau_charge_;

  // transverse mass of each tau with the MET: mT = sqrt(2 pT MET (1-cos dphi))
  std::vector<float> tau_mT_;

  // example ID/discriminator
  std::vector<float> tau_idDecayModeNewDMs_;
  std::vector<int> tau_decayMode_;

  //deepTau Info
  std::vector<float> tau_deepTau2018v2p5_VSjet_raw_;
  std::vector<float> tau_deepTau2018v2p5_VSe_raw_;
  std::vector<float> tau_deepTau2018v2p5_VSmu_raw_;

  std::vector<int> tau_VSjet_VVVLoose_;
  std::vector<int> tau_VSjet_VVLoose_;
  std::vector<int> tau_VSjet_VLoose_;
  std::vector<int> tau_VSjet_Loose_;
  std::vector<int> tau_VSjet_Medium_;
  std::vector<int> tau_VSjet_Tight_;
  std::vector<int> tau_VSjet_VTight_;
  std::vector<int> tau_VSjet_VVTight_;

  std::vector<int> tau_VSe_VVVLoose_;
  std::vector<int> tau_VSe_VVLoose_;
  std::vector<int> tau_VSe_VLoose_;
  std::vector<int> tau_VSe_Loose_;
  std::vector<int> tau_VSe_Medium_;
  std::vector<int> tau_VSe_Tight_;
  std::vector<int> tau_VSe_VTight_;
  std::vector<int> tau_VSe_VVTight_;

  std::vector<int> tau_VSmu_VLoose_;
  std::vector<int> tau_VSmu_Loose_;
  std::vector<int> tau_VSmu_Medium_;
  std::vector<int> tau_VSmu_Tight_;

  //non-DeepTau isolation variables
  std::vector<float> tau_chargedIsoPtSum_;
  std::vector<float> tau_neutralIsoPtSum_;
  std::vector<float> tau_puCorrPtSum_;
};

TauNtuplizer::TauNtuplizer(const edm::ParameterSet& iConfig)
{
  usesResource("TFileService");
  edm::Service<TFileService> fs;

  tauToken_      = consumes<std::vector<pat::Tau>>(iConfig.getParameter<edm::InputTag>("taus"));
  metToken_      = consumes<std::vector<pat::MET>>(iConfig.getParameter<edm::InputTag>("mets"));
  metPuppiToken_ = consumes<std::vector<pat::MET>>(iConfig.getParameter<edm::InputTag>("metsPuppi"));
  muonToken_     = consumes<std::vector<pat::Muon>>(iConfig.getParameter<edm::InputTag>("muons"));
  vtxToken_      = consumes<std::vector<reco::Vertex>>(iConfig.getParameter<edm::InputTag>("vertices"));

  tree_ = fs->make<TTree>("Events", "Tau tree");

  // event id
  tree_->Branch("run",   &run_);
  tree_->Branch("lumi",  &lumi_);
  tree_->Branch("event", &event_);

  // event-level
  tree_->Branch("nVtx", &nVtx_);
  tree_->Branch("pv_z", &pv_z_);

  // MET
  tree_->Branch("met_pt",    &met_pt_);
  tree_->Branch("met_phi",   &met_phi_);
  tree_->Branch("met_sumEt", &met_sumEt_);
  tree_->Branch("met_raw_pt",      &met_raw_pt_);
  tree_->Branch("met_raw_phi",     &met_raw_phi_);
  tree_->Branch("met_puppi_pt",    &met_puppi_pt_);
  tree_->Branch("met_puppi_phi",   &met_puppi_phi_);
  tree_->Branch("met_puppi_sumEt", &met_puppi_sumEt_);

  // muons
  tree_->Branch("nMuon",         &nMuon_);
  tree_->Branch("mu_pt",         &mu_pt_);
  tree_->Branch("mu_eta",        &mu_eta_);
  tree_->Branch("mu_phi",        &mu_phi_);
  tree_->Branch("mu_charge",     &mu_charge_);
  tree_->Branch("mu_isLoose",    &mu_isLoose_);
  tree_->Branch("mu_isMedium",   &mu_isMedium_);
  tree_->Branch("mu_isTight",    &mu_isTight_);
  tree_->Branch("mu_pfRelIso04", &mu_pfRelIso04_);

  // taus
  tree_->Branch("nTau", &nTau_);
  tree_->Branch("tau_pt", &tau_pt_);
  tree_->Branch("tau_eta", &tau_eta_);
  tree_->Branch("tau_phi", &tau_phi_);
  tree_->Branch("tau_mass", &tau_mass_);
  tree_->Branch("tau_charge", &tau_charge_);
  tree_->Branch("tau_mT", &tau_mT_);
  tree_->Branch("tau_idDecayModeNewDMs", &tau_idDecayModeNewDMs_);
  tree_->Branch("tau_decayMode", &tau_decayMode_);
  tree_->Branch("tau_deepTau2018v2p5_VSjet_raw", &tau_deepTau2018v2p5_VSjet_raw_);
  tree_->Branch("tau_deepTau2018v2p5_VSe_raw",   &tau_deepTau2018v2p5_VSe_raw_);
  tree_->Branch("tau_deepTau2018v2p5_VSmu_raw",  &tau_deepTau2018v2p5_VSmu_raw_);

  tree_->Branch("tau_VSjet_VVVLoose",  &tau_VSjet_VVVLoose_);
  tree_->Branch("tau_VSjet_VVLoose",  &tau_VSjet_VVLoose_);
  tree_->Branch("tau_VSjet_VLoose",  &tau_VSjet_VLoose_);
  tree_->Branch("tau_VSjet_Loose",   &tau_VSjet_Loose_);
  tree_->Branch("tau_VSjet_Medium",  &tau_VSjet_Medium_);
  tree_->Branch("tau_VSjet_Tight",   &tau_VSjet_Tight_);
  tree_->Branch("tau_VSjet_VTight",   &tau_VSjet_VTight_);
  tree_->Branch("tau_VSjet_VVTight",   &tau_VSjet_VVTight_);

  tree_->Branch("tau_VSe_VVVLoose",  &tau_VSe_VVVLoose_);
  tree_->Branch("tau_VSe_VVLoose",   &tau_VSe_VVLoose_);
  tree_->Branch("tau_VSe_VLoose",    &tau_VSe_VLoose_);
  tree_->Branch("tau_VSe_Loose",     &tau_VSe_Loose_);
  tree_->Branch("tau_VSe_Medium",    &tau_VSe_Medium_);
  tree_->Branch("tau_VSe_Tight",     &tau_VSe_Tight_);
  tree_->Branch("tau_VSe_VTight",     &tau_VSe_VTight_);
  tree_->Branch("tau_VSe_VVTight",     &tau_VSe_VVTight_);

  tree_->Branch("tau_VSmu_VLoose",   &tau_VSmu_VLoose_);
  tree_->Branch("tau_VSmu_Loose",    &tau_VSmu_Loose_);
  tree_->Branch("tau_VSmu_Medium",   &tau_VSmu_Medium_);
  tree_->Branch("tau_VSmu_Tight",    &tau_VSmu_Tight_);

  tree_->Branch("tau_chargedIsoPtSum", &tau_chargedIsoPtSum_);
  tree_->Branch("tau_neutralIsoPtSum", &tau_neutralIsoPtSum_);
  tree_->Branch("tau_puCorrPtSum", &tau_puCorrPtSum_);
}

void TauNtuplizer::analyze(const edm::Event& iEvent, const edm::EventSetup&)
{
  // clear muon vectors
  mu_pt_.clear();
  mu_eta_.clear();
  mu_phi_.clear();
  mu_charge_.clear();
  mu_isLoose_.clear();
  mu_isMedium_.clear();
  mu_isTight_.clear();
  mu_pfRelIso04_.clear();

  // clear tau vectors
  tau_pt_.clear();
  tau_eta_.clear();
  tau_phi_.clear();
  tau_mass_.clear();
  tau_charge_.clear();
  tau_mT_.clear();
  tau_idDecayModeNewDMs_.clear();
  tau_decayMode_.clear();

  tau_deepTau2018v2p5_VSjet_raw_.clear();
  tau_deepTau2018v2p5_VSe_raw_.clear();
  tau_deepTau2018v2p5_VSmu_raw_.clear();

  tau_VSjet_VVVLoose_.clear();
  tau_VSjet_VVLoose_.clear();
  tau_VSjet_VLoose_.clear();
  tau_VSjet_Loose_.clear();
  tau_VSjet_Medium_.clear();
  tau_VSjet_Tight_.clear();
  tau_VSjet_VTight_.clear();
  tau_VSjet_VVTight_.clear();

  tau_VSe_VVVLoose_.clear();
  tau_VSe_VVLoose_.clear();
  tau_VSe_VLoose_.clear();
  tau_VSe_Loose_.clear();
  tau_VSe_Medium_.clear();
  tau_VSe_Tight_.clear();
  tau_VSe_VTight_.clear();
  tau_VSe_VVTight_.clear();

  tau_VSmu_VLoose_.clear();
  tau_VSmu_Loose_.clear();
  tau_VSmu_Medium_.clear();
  tau_VSmu_Tight_.clear();

  tau_chargedIsoPtSum_.clear();
  tau_neutralIsoPtSum_.clear();
  tau_puCorrPtSum_.clear();

  // ---- event id ----
  run_   = iEvent.id().run();
  lumi_  = iEvent.luminosityBlock();
  event_ = iEvent.id().event();

  // ---- primary vertices ----
  edm::Handle<std::vector<reco::Vertex>> vertices;
  iEvent.getByToken(vtxToken_, vertices);

  nVtx_ = 0;
  pv_z_ = -999.f;
  const reco::Vertex* pv = nullptr;
  if (vertices.isValid()) {
    for (const auto& v : *vertices) {
      if (!v.isFake() && v.ndof() > 4 && std::abs(v.z()) < 24. && v.position().Rho() < 2.) {
        if (pv == nullptr) {        // first good vertex = the primary vertex
          pv = &v;
          pv_z_ = v.z();
        }
        nVtx_++;
      }
    }
  }

  // ---- MET ----
  edm::Handle<std::vector<pat::MET>> mets;
  iEvent.getByToken(metToken_, mets);

  met_pt_      = -999.f;
  met_phi_     = -999.f;
  met_sumEt_   = -999.f;
  met_raw_pt_  = -999.f;
  met_raw_phi_ = -999.f;
  if (mets.isValid() && !mets->empty()) {
    const pat::MET& met = mets->front();
    met_pt_      = met.pt();              // Type-1 corrected PF MET (default)
    met_phi_     = met.phi();
    met_sumEt_   = met.sumEt();
    met_raw_pt_  = met.uncorrectedPt();   // raw PF MET (no JEC propagated)
    met_raw_phi_ = met.uncorrectedPhi();
  }

  // ---- PUPPI MET ----
  edm::Handle<std::vector<pat::MET>> metsPuppi;
  iEvent.getByToken(metPuppiToken_, metsPuppi);

  met_puppi_pt_    = -999.f;
  met_puppi_phi_   = -999.f;
  met_puppi_sumEt_ = -999.f;
  if (metsPuppi.isValid() && !metsPuppi->empty()) {
    const pat::MET& metP = metsPuppi->front();
    met_puppi_pt_    = metP.pt();
    met_puppi_phi_   = metP.phi();
    met_puppi_sumEt_ = metP.sumEt();
  }

  // ---- muons ----
  edm::Handle<std::vector<pat::Muon>> muons;
  iEvent.getByToken(muonToken_, muons);

  nMuon_ = 0;
  if (muons.isValid()) {
    for (const auto& mu : *muons) {
      nMuon_++;
      mu_pt_.push_back(mu.pt());
      mu_eta_.push_back(mu.eta());
      mu_phi_.push_back(mu.phi());
      mu_charge_.push_back(mu.charge());
      mu_isLoose_.push_back(mu.isLooseMuon() ? 1 : 0);
      mu_isMedium_.push_back(mu.isMediumMuon() ? 1 : 0);
      mu_isTight_.push_back((pv != nullptr && mu.isTightMuon(*pv)) ? 1 : 0);

      // PF combined relative isolation, dBeta-corrected (cone 0.4)
      const auto& iso = mu.pfIsolationR04();
      float relIso = (iso.sumChargedHadronPt +
                      std::max(0.f, iso.sumNeutralHadronEt + iso.sumPhotonEt - 0.5f * iso.sumPUPt)) /
                     (mu.pt() > 0 ? mu.pt() : 1.f);
      mu_pfRelIso04_.push_back(relIso);
    }
  }

  // ---- taus ----
  edm::Handle<std::vector<pat::Tau>> taus;
  iEvent.getByToken(tauToken_, taus);

  nTau_ = 0;
  for (const auto& tau : *taus) {
    //output tau IDs available in the file (very verbose, for debuggging...)
    //for (const auto& id : tau.tauIDs()) {
    //  std::cout << "  " << id.first
    //          << " = " << id.second
    //          << std::endl;
    //}


    //only NewDMs are used for analysis now
    if(tau.tauID("decayModeFindingNewDMs") > 0){
      nTau_++;
      tau_pt_.push_back(tau.pt());
      tau_eta_.push_back(tau.eta());
      tau_phi_.push_back(tau.phi());
      tau_mass_.push_back(tau.mass());
      tau_charge_.push_back(tau.charge());

      // transverse mass with the MET
      float mT = -999.f;
      if (met_pt_ > 0) {
        float dphi = reco::deltaPhi(tau.phi(), met_phi_);
        mT = std::sqrt(2.f * tau.pt() * met_pt_ * (1.f - std::cos(dphi)));
      }
      tau_mT_.push_back(mT);

      tau_idDecayModeNewDMs_.push_back(
        tau.tauID("decayModeFindingNewDMs")
      );

      //decay mode
      tau_decayMode_.push_back(tau.decayMode());

      //deeptau
      tau_deepTau2018v2p5_VSjet_raw_.push_back(
        safeTauID(tau, "byDeepTau2018v2p5VSjetraw")
      );

      tau_deepTau2018v2p5_VSe_raw_.push_back(
        safeTauID(tau, "byDeepTau2018v2p5VSeraw")
      );

      tau_deepTau2018v2p5_VSmu_raw_.push_back(
        safeTauID(tau, "byDeepTau2018v2p5VSmuraw")
      );

      // VSjet
      tau_VSjet_VVVLoose_.push_back(safeTauID(tau, "byVVVLooseDeepTau2018v2p5VSjet"));
      tau_VSjet_VVLoose_.push_back(safeTauID(tau, "byVVLooseDeepTau2018v2p5VSjet"));
      tau_VSjet_VLoose_.push_back(safeTauID(tau, "byVLooseDeepTau2018v2p5VSjet"));
      tau_VSjet_Loose_.push_back(safeTauID(tau, "byLooseDeepTau2018v2p5VSjet"));
      tau_VSjet_Medium_.push_back(safeTauID(tau, "byMediumDeepTau2018v2p5VSjet"));
      tau_VSjet_Tight_.push_back(safeTauID(tau, "byTightDeepTau2018v2p5VSjet"));
      tau_VSjet_VTight_.push_back(safeTauID(tau, "byVTightDeepTau2018v2p5VSjet"));
      tau_VSjet_VVTight_.push_back(safeTauID(tau, "byVVTightDeepTau2018v2p5VSjet"));

      // VSe
      tau_VSe_VVVLoose_.push_back(safeTauID(tau, "byVVVLooseDeepTau2018v2p5VSe"));
      tau_VSe_VVLoose_.push_back(safeTauID(tau, "byVVLooseDeepTau2018v2p5VSe"));
      tau_VSe_VLoose_.push_back(safeTauID(tau, "byVLooseDeepTau2018v2p5VSe"));
      tau_VSe_Loose_.push_back(safeTauID(tau, "byLooseDeepTau2018v2p5VSe"));
      tau_VSe_Medium_.push_back(safeTauID(tau, "byMediumDeepTau2018v2p5VSe"));
      tau_VSe_Tight_.push_back(safeTauID(tau, "byTightDeepTau2018v2p5VSe"));
      tau_VSe_VTight_.push_back(safeTauID(tau, "byVTightDeepTau2018v2p5VSe"));
      tau_VSe_VVTight_.push_back(safeTauID(tau, "byVVTightDeepTau2018v2p5VSe"));

      // VSmu
      tau_VSmu_VLoose_.push_back(safeTauID(tau, "byVLooseDeepTau2018v2p5VSmu"));
      tau_VSmu_Loose_.push_back(safeTauID(tau, "byLooseDeepTau2018v2p5VSmu"));
      tau_VSmu_Medium_.push_back(safeTauID(tau, "byMediumDeepTau2018v2p5VSmu"));
      tau_VSmu_Tight_.push_back(safeTauID(tau, "byTightDeepTau2018v2p5VSmu"));

      //isolation variables without Deeptau
      tau_chargedIsoPtSum_.push_back(safeTauID(tau, "chargedIsoPtSum"));
      tau_neutralIsoPtSum_.push_back(safeTauID(tau, "neutralIsoPtSum"));
      tau_puCorrPtSum_.push_back(safeTauID(tau, "puCorrPtSum"));
    }
  }

  tree_->Fill();
}

DEFINE_FWK_MODULE(TauNtuplizer);
