from pathlib import Path

# =====================================================
# PROJECT ROOT
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

# =====================================================
# APPLICATION
# =====================================================

APP_NAME = "BankCX Agent"
APP_VERSION = "1.0.0"

LOG_LEVEL = "INFO"

# =====================================================
# DATA DIRECTORY
# =====================================================

DATA_DIR = BASE_DIR / "data"

CUSTOMERS_CSV = DATA_DIR / "customers.csv"
TRANSACTIONS_CSV = DATA_DIR / "transactions.csv"
COMPLAINTS_CSV = DATA_DIR / "complaints.csv"
FAILURE_REASONS_CSV = DATA_DIR / "failure_reasons.csv"
AUDIT_LOG_CSV = DATA_DIR / "audit_log.csv"

# =====================================================
# POLICY DOCUMENTS
# =====================================================

POLICY_DIR = BASE_DIR / "policies"

UPI_POLICY = POLICY_DIR / "upi_failed_transaction.txt"
PENDING_POLICY = POLICY_DIR / "pending_transaction.txt"
REFUND_POLICY = POLICY_DIR / "refund_policy.txt"
DISPUTE_POLICY = POLICY_DIR / "dispute_resolution_policy.txt"
ESCALATION_POLICY = POLICY_DIR / "escalation_policy.txt"
SECURITY_POLICY = POLICY_DIR / "security_access_policy.txt"

# =====================================================
# RAG CONFIGURATION
# =====================================================

RAG_DIR = BASE_DIR / "rag"

CHROMA_DB_PATH = str(RAG_DIR / "chroma_db")

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

TOP_K_RESULTS = 3

# # =====================================================
# # vLLM CONFIGURATION
# # =====================================================

# VLLM_BASE_URL = "http://localhost:8000/v1"

# VLLM_ENDPOINT = f"{VLLM_BASE_URL}/chat/completions"

# MODELS_URL = f"{VLLM_BASE_URL}/models"

# =====================================================
# LLM CONFIGURATION
# =====================================================

VLLM_BASE_URL = "http://localhost:8000/v1"

CHAT_COMPLETIONS_URL = (
    f"{VLLM_BASE_URL}/chat/completions"
)

MODELS_URL = (
    f"{VLLM_BASE_URL}/models"
)

DEFAULT_MODEL = "Qwen/Qwen2-7B-Instruct"

# =====================================================
# SUPPORTED MODELS
# =====================================================

MODEL_OPTIONS = {
    "deepseek": "deepseek-r1-14b",
    "qwen": "Qwen/Qwen2-7B-Instruct"
}

DEFAULT_MODEL = MODEL_OPTIONS["qwen"]

# =====================================================
# COMPLAINT SETTINGS
# =====================================================

DEFAULT_PRIORITY = "MEDIUM"
DEFAULT_ASSIGNED_TEAM = "PAYMENTS"

# =====================================================
# SECURITY SETTINGS
# =====================================================

ENABLE_GUARDRAILS = True
ENABLE_AUDIT_LOGGING = True
MASK_PII = True

# =====================================================
# STREAMLIT SETTINGS
# =====================================================

PAGE_TITLE = "BankCX Agent"
PAGE_ICON = "🏦"
LAYOUT = "wide"

# =====================================================
# TEST DATA
# =====================================================

DEMO_CUSTOMER_ID = 1001
DEMO_TRANSACTION_ID = "TXN100324"
DEMO_COMPLAINT_ID = "CMP100001"