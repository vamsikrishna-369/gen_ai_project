def classify_contract(text):
    text = text.lower()

    if "employment" in text or "employee" in text:
        return "Employment Agreement"
    elif "vendor" in text or "supplier" in text:
        return "Vendor Contract"
    elif "lease" in text or "rent" in text:
        return "Lease Agreement"
    elif "partnership" in text:
        return "Partnership Deed"
    else:
        return "Service Contract"
