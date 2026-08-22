import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV file
df = pd.read_csv("everscreen_marketing.csv")

# -----------------------------
# Create Marketing Metrics
# -----------------------------

# Click-Through Rate
df["CTR (%)"] = (df["Clicks"] / df["Impressions"]) * 100

# Conversion Rate
df["Conversion Rate (%)"] = (df["Conversions"] / df["Clicks"]) * 100

# Cost Per Click
df["CPC"] = df["Ad_Spend"] / df["Clicks"]

# Cost Per Conversion
df["Cost Per Conversion"] = df["Ad_Spend"] / df["Conversions"]

# Return on Ad Spend
df["ROAS"] = df["Revenue"] / df["Ad_Spend"]

# Profit
df["Profit"] = df["Revenue"] - df["Ad_Spend"]


# -----------------------------
# Print Results
# -----------------------------

print("\nEVERSCREEN MARKETING CAMPAIGN ANALYSIS\n")

print(df)

print("\nCampaign with Highest Revenue:")
print(df.loc[df["Revenue"].idxmax(), ["Campaign", "Revenue"]])

print("\nCampaign with Best ROAS:")
print(df.loc[df["ROAS"].idxmax(), ["Campaign", "ROAS"]])

print("\nCampaign with Most Profit:")
print(df.loc[df["Profit"].idxmax(), ["Campaign", "Profit"]])


# -----------------------------
# Revenue by Campaign Chart
# -----------------------------

plt.figure(figsize=(10, 6))

plt.bar(df["Campaign"], df["Revenue"])

plt.title("Everscreen Revenue by Marketing Campaign")
plt.xlabel("Campaign")
plt.ylabel("Revenue ($)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()


# -----------------------------
# ROAS by Campaign Chart
# -----------------------------

plt.figure(figsize=(10, 6))

plt.bar(df["Campaign"], df["ROAS"])

plt.title("Return on Ad Spend by Campaign")
plt.xlabel("Campaign")
plt.ylabel("ROAS")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()
