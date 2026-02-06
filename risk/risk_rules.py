RISK_KEYWORDS = {
    "High": [
        "indemnify", "penalty", "liquidated damages",
        "non-compete", "exclusive", "terminate immediately"
    ],
    "Medium": [
        "auto-renew", "lock-in", "arbitration",
        "jurisdiction", "confidentiality"
    ]
}

def detect_risk(clause):
    clause_lower = clause.lower()

    for level, keywords in RISK_KEYWORDS.items():
        for word in keywords:
            if word in clause_lower:
                return level, word

    return "Low", None
