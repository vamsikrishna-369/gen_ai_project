import re

def extract_clauses(text):
    clauses = re.split(r'\n\d+[\.\)]\s+', text)
    cleaned = [c.strip() for c in clauses if len(c.strip()) > 50]
    return cleaned
