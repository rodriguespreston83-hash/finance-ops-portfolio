"""Generate realistic invoices + bank receipts with intentional mismatches."""
import pandas as pd, numpy as np, random, os
from datetime import datetime, timedelta

random.seed(42); np.random.seed(42)

CLIENTS = [
    "Vantage Logistics Ltd","Orion Retail Group","Helix Manufacturing PLC",
    "Pinnacle Consulting Ltd","Crest Media Ltd","Apex Distributors",
    "Solaris Tech","BluePeak Solutions","Kinetic Group","Meridian Insurance",
    "Stratos Partners","Nexus Brokers Ltd","Summit Financial","Catalyst Holdings",
    "Vertex Corp","Argon Enterprises","Fusion Media","Delta Freight Co",
    "Cobalt Systems","Prism Analytics Ltd"
]

# Payer name variants (simulates how names appear in bank statements)
PAYER_VARIANTS = {
    "Vantage Logistics Ltd": ["Vantage Logistics", "VANTAGE LOG LTD", "Vantage Logstcs"],
    "Orion Retail Group": ["Orion Retail Grp", "ORION RETAIL", "Orion Retail Group Ltd"],
    "Helix Manufacturing PLC": ["Helix Mfg", "HELIX MANUFACTURING", "Helix Manufact PLC"],
    "Pinnacle Consulting Ltd": ["Pinnacle Consulting", "PINNACLE CONSULT", "Pinnacle Ltd"],
    "Crest Media Ltd": ["Crest Media", "CREST MEDIA LTD", "Crest Med"],
    "Apex Distributors": ["Apex Dist", "APEX DISTRIBUTORS LTD", "Apex Distribution"],
    "Solaris Tech": ["Solaris Technology", "SOLARIS TECH LTD", "Solaris"],
    "BluePeak Solutions": ["Bluepeak", "BLUEPEAK SOLUTIONS", "Blue Peak Sol"],
    "Kinetic Group": ["Kinetic Grp", "KINETIC GROUP LTD", "Kinetic"],
    "Meridian Insurance": ["Meridian Ins", "MERIDIAN INSURANCE LTD", "Meridian"],
    "Stratos Partners": ["Stratos", "STRATOS PARTNERS LTD", "Stratos Part"],
    "Nexus Brokers Ltd": ["Nexus Brokers", "NEXUS BROK", "Nexus Ltd"],
    "Summit Financial": ["Summit Fin", "SUMMIT FINANCIAL LTD", "Summit"],
    "Catalyst Holdings": ["Catalyst", "CATALYST HOLDINGS LTD", "Catalyst Hold"],
    "Vertex Corp": ["Vertex Corporation", "VERTEX CORP LTD", "Vertex"],
    "Argon Enterprises": ["Argon", "ARGON ENTERPRISES LTD", "Argon Ent"],
    "Fusion Media": ["Fusion Med", "FUSION MEDIA LTD", "Fusion"],
    "Delta Freight Co": ["Delta Freight", "DELTA FREIGHT LTD", "Delta"],
    "Cobalt Systems": ["Cobalt", "COBALT SYSTEMS LTD", "Cobalt Sys"],
    "Prism Analytics Ltd": ["Prism Analytics", "PRISM ANALYT", "Prism Ltd"],
}


def generate_data(n_invoices=50, output_dir="data"):
    os.makedirs(output_dir, exist_ok=True)
    base = datetime(2024, 1, 1)

    # Generate invoices
    invoices = []
    for i in range(n_invoices):
        client = CLIENTS[i % len(CLIENTS)]
        amount = round(random.uniform(500, 45000), 2)
        inv_date = base + timedelta(days=random.randint(0, 180))
        invoices.append({
            "invoice_id": f"INV-2024-{str(i+1).zfill(4)}",
            "client_name": client,
            "amount_eur": amount,
            "currency": random.choice(["EUR", "GBP", "USD"]),
            "invoice_date": inv_date.strftime("%Y-%m-%d"),
            "due_date": (inv_date + timedelta(days=30)).strftime("%Y-%m-%d"),
            "policy_ref": f"POL-{random.randint(10000,99999)}",
        })

    inv_df = pd.DataFrame(invoices)
    inv_df.to_csv(f"{output_dir}/invoices.csv", index=False)

    # Generate receipts — mix of matchable and not
    receipts = []
    matched_invoice_ids = random.sample(range(n_invoices), k=int(n_invoices * 0.75))

    for idx in matched_invoice_ids:
        inv = invoices[idx]
        client = inv["client_name"]
        payer = random.choice(PAYER_VARIANTS.get(client, [client]))
        scenario = random.choice(["exact_ref", "near_amount", "name_only", "clean"])
        amount = inv["amount_eur"]

        if scenario == "near_amount":
            amount = round(amount * random.uniform(0.99, 1.01), 2)
            remit_ref = ""
        elif scenario == "exact_ref":
            remit_ref = inv["invoice_id"]
        elif scenario == "name_only":
            remit_ref = ""
        else:
            remit_ref = inv["invoice_id"]

        pay_date = datetime.strptime(inv["invoice_date"], "%Y-%m-%d") + timedelta(days=random.randint(25, 65))
        receipts.append({
            "receipt_id": f"RCP-{str(idx+1).zfill(4)}",
            "payer_name": payer,
            "amount": amount,
            "currency": inv["currency"],
            "payment_date": pay_date.strftime("%Y-%m-%d"),
            "remittance_ref": remit_ref,
            "bank_ref": f"BANK-{random.randint(100000,999999)}",
        })

    # Add some genuinely unmatched receipts
    for j in range(8):
        receipts.append({
            "receipt_id": f"RCP-UNK-{j+1:02d}",
            "payer_name": f"Unknown Payer {j+1}",
            "amount": round(random.uniform(200, 8000), 2),
            "currency": "EUR",
            "payment_date": (base + timedelta(days=random.randint(100,200))).strftime("%Y-%m-%d"),
            "remittance_ref": "",
            "bank_ref": f"BANK-UNK-{random.randint(100000,999999)}",
        })

    rec_df = pd.DataFrame(receipts)
    rec_df.to_csv(f"{output_dir}/receipts.csv", index=False)
    print(f"Generated {len(inv_df)} invoices → {output_dir}/invoices.csv")
    print(f"Generated {len(rec_df)} receipts → {output_dir}/receipts.csv")
    return inv_df, rec_df


if __name__ == "__main__":
    generate_data()
