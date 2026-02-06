# config.py

APP_NAME = "GenAI Legal Assistant for Indian SMEs"

SUPPORTED_LANGUAGES = ["en", "hi"]

# Risk score mapping
RISK_SCORE_MAP = {
    "Low": 10,
    "Medium": 45,
    "High": 80
}

# Audit log file
AUDIT_LOG_FILE = "audit_logs/logs.json"

# LLM configuration
LLM_MODEL = "gpt-4"
LLM_TEMPERATURE = 0.3
