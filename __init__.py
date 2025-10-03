"""
Quantum-Enhanced Advanced AI Models Module
==========================================
Advanced AI models with quantum enhancement for financial analysis.
"""

# Import all quantum-enhanced AI model modules
from .self_supervised import *
from .explainable_ai import *
from .federated_learning import *
from .multimodal_ai import *
from .temporal_models import *

__all__ = [
    # Self-supervised learning
    "QuantumEnhancedSimCLR",
    "quantum_simclr",
    "QuantumEnhancedBYOL",
    "quantum_byol",
    "QuantumEnhancedDINO",
    "quantum_dino",
    "QuantumEnhancedFinancialBERT",
    "quantum_financial_bert",
    "QuantumSelfSupervisedOrchestration",
    "quantum_self_supervised_orchestration",
    
    # Explainable AI
    "QuantumEnhancedSHAPExplainer",
    "quantum_shap_explainer",
    "QuantumEnhancedLIMEExplainer",
    "quantum_lime_explainer",
    "QuantumExplainableAIOrchestration",
    "quantum_explainable_ai_orchestration",
    
    # Federated Learning
    "QuantumFederatedLearning",
    "QuantumFederatedConfig",
    "QuantumModelUpdate",
    "QuantumGlobalModel",
    "QuantumDifferentialPrivacy",
    "QuantumSecureAggregation",
    "FederatedRole",
    "AggregationMethod",
    "PrivacyLevel",
    "quantum_federated_learning",
    
    # Multi-modal AI
    "QuantumMultiModalAI",
    "QuantumChartPatternDetector",
    "QuantumImageAnalysis",
    "ImageType",
    "ChartPattern",
    "quantum_multimodal_ai",
    
    # Temporal Models
    "QuantumTemporalAI",
    "QuantumLSTM",
    "QuantumTransformer",
    "QuantumAttentionLSTM",
    "QuantumTemporalResult",
    "ModelType",
    "PredictionType",
    "quantum_temporal_ai"
]



