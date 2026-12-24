"""Step 1: create synthetic vendor data and policy documents."""
import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

random.seed(42)
TODAY = date(2026, 12, 1)  # fixed so answers stay reproducible

rows = []
for i in range(1, 201):
    access = random.choice(["none", "internal", "confidential", "pii"])
    findings = random.randint(0, 8)
    score = {"none": 0, "internal": 1, "confidential": 2, "pii": 3}[access]
    score += (findings >= 3) + (findings >= 6)
    tier = "high" if score >= 4 else "medium" if score >= 2 else "low"
    if random.random() < 0.08:  # random exceptions to the rule
        tier = random.choice(["low", "medium", "high"])
    rows.append({
        "vendor_id": f"V{i:03d}",
        "name": f"Vendor {i:03d}",
        "category": random.choice(["cloud", "payroll", "marketing", "legal", "logistics"]),
        "data_access_level": access,
        "last_assessment_date": TODAY - timedelta(days=random.randint(10, 900)),
        "open_findings": findings,
        "risk_tier": tier,
    })

Path("data/policies").mkdir(parents=True, exist_ok=True)
pd.DataFrame(rows).to_csv("data/vendors.csv", index=False)

policies = {
    "onboarding": "Every new vendor needs a risk assessment before receiving any company data.",
    "reassessment": "Reassess high-risk vendors every 12 months, medium every 24, and low every 36.",
    "data_access": "Vendors handling PII need a signed data processing agreement and encryption.",
    "findings": "Critical findings must be fixed within 30 days. Other findings within 90 days.",
    "offboarding": "On contract end, revoke access within 24 hours and get proof of data deletion.",
}
for name, text in policies.items():
    Path(f"data/policies/{name}.md").write_text(f"# {name.replace('_', ' ').title()}\n\n{text}\n")

print(pd.DataFrame(rows)["risk_tier"].value_counts())