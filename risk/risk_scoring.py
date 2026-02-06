from config import RISK_SCORE_MAP

def risk_score(level):
    return RISK_SCORE_MAP.get(level, 10)
