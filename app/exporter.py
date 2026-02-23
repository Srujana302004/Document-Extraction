import json
import pandas as pd

def export_json(data, filename):
    with open(f"output/{filename}.json", "w") as f:
        json.dump(data, f, indent=4)

def export_excel(data, filename):
    if data["Line Items"]:
        df = pd.DataFrame(data["Line Items"])
        df.to_excel(f"output/{filename}.xlsx", index=False)