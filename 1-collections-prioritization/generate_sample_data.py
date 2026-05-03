"""Generate sample_ar_aging.csv for demo purposes."""
import pandas as pd, random, numpy as np
from datetime import datetime, timedelta

random.seed(42); np.random.seed(42)

clients = [
    "Vantage Logistics Ltd","Orion Retail Group","Helix Manufacturing",
    "Pinnacle Consulting","Crest Media Ltd","Apex Distributors",
    "Solaris Tech","BluePeak Solutions","Kinetic Group","Meridian Insurance",
    "Stratos Partners","Nexus Brokers","Summit Financial","Catalyst Holdings",
    "Vertex Corp","Argon Enterprises","Fusion Media","Delta Freight",
    "Cobalt Systems","Prism Analytics"
]

rows = []
base = datetime(2024, 1, 1)
for i, client in enumerate(clients):
    days_over = random.choice([5,12,18,30,45,58,61,74,82,92,105,120,5,20,35,60,90,45,30,15])
    amount = round(random.uniform(800, 55000), 2)
    dispute = random.random() < 0.25
    last_contact = random.randint(1, 60)
    inv_date = (datetime.now() - timedelta(days=days_over+30)).strftime("%Y-%m-%d")
    rows.append({
        "invoice_id": f"INV-2024-{str(i+1).zfill(4)}",
        "account_name": client,
        "amount_eur": amount,
        "currency": random.choice(["EUR","GBP","USD"]),
        "days_overdue": days_over,
        "invoice_date": inv_date,
        "last_contact_days_ago": last_contact,
        "dispute_flag": dispute,
        "contact_email": f"finance@{client.lower().replace(' ','')[:12]}.com",
        "region": random.choice(["UK","IE","DE","FR","ES","NL"])
    })

pd.DataFrame(rows).to_csv("sample_ar_aging.csv", index=False)
print("Generated sample_ar_aging.csv with", len(rows), "accounts")
