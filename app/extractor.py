import re

def extract_invoice(text):
    vendor = re.search(r"Vendor\s*:\s*(.*)", text)
    invoice_number = re.search(r"Invoice\s*Number\s*:\s*(\S+)", text)
    invoice_date = re.search(r"Invoice\s*Date\s*:\s*(.*)", text)

    return {
        "Document Type": "Invoice",
        "Vendor Name": vendor.group(1) if vendor else None,
        "Invoice Number": invoice_number.group(1) if invoice_number else None,
        "Invoice Date": invoice_date.group(1) if invoice_date else None,
        "Line Items": []
    }

def extract_packing_list(text):
    po = re.search(r"PO\s*Number\s*:\s*(\S+)", text)
    ship_to = re.search(r"Ship\s*To\s*:\s*(.*)", text)

    return {
        "Document Type": "Packing List",
        "PO Number": po.group(1) if po else None,
        "Ship To": ship_to.group(1) if ship_to else None,
        "Line Items": []
    }