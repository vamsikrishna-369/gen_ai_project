import spacy

nlp = spacy.load("en_core_web_sm")

CUSTOM_LABELS = {
    "PERSON": "Party",
    "ORG": "Organization",
    "DATE": "Date",
    "GPE": "Jurisdiction",
    "MONEY": "Amount"
}

def extract_entities(text):
    doc = nlp(text)
    entities = []

    for ent in doc.ents:
        if ent.label_ in CUSTOM_LABELS:
            entities.append({
                "text": ent.text,
                "label": CUSTOM_LABELS[ent.label_]
            })

    return entities
