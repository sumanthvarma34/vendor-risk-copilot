import pandas as pd

df = pd.read_csv("data/vendors.csv")

print("PII vendors:", (df["data_access_level"] == "pii").sum())
print("Cloud vendors:", (df["category"] == "cloud").sum())
print("Average open findings:", round(df["open_findings"].mean(), 2))
print("High risk, over 5 findings:",
      ((df["risk_tier"] == "high") & (df["open_findings"] > 5)).sum())