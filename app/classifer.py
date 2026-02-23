def classify_document(text):
    text = text.lower()

    if "invoice" in text and "invoice number" in text:
        return "Invoice"
    elif "packing list" in text or "ship to" in text:
        return "Packing List"
    else:
        return "Unknown"