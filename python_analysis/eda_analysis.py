import pandas as pd

# Load dataset
df = pd.read_csv("data/superstore.csv", encoding="latin1")

# Remove corrupted/unnecessary column if present
if "è®°å½æ°" in df.columns:
    df = df.drop(columns=["è®°å½æ°"])

# Try converting date columns correctly
df["Order.Date"] = pd.to_datetime(df["Order.Date"], errors="coerce")
df["Ship.Date"] = pd.to_datetime(df["Ship.Date"], errors="coerce")

# Create Month-Year column for trend analysis
df["Month_Year"] = df["Order.Date"].dt.to_period("M").astype(str)

# =========================
# FINAL DATA CHECK
# =========================
print("===== FINAL CLEANED INFO =====")
print(df.info())

print("\n===== NULLS AFTER DATE FIX =====")
print(df[["Order.Date", "Ship.Date"]].isnull().sum())

# =========================
# KPI SUMMARY
# =========================
print("\n===== KPI SUMMARY =====")
print("Total Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())
print("Total Orders:", df["Order.ID"].nunique())
print("Total Customers:", df["Customer.ID"].nunique())

# =========================
# CATEGORY ANALYSIS
# =========================
print("\n===== SALES BY CATEGORY =====")
print(df.groupby("Category")["Sales"].sum().sort_values(ascending=False))

print("\n===== PROFIT BY CATEGORY =====")
print(df.groupby("Category")["Profit"].sum().sort_values(ascending=False))

# =========================
# SUB-CATEGORY ANALYSIS
# =========================
print("\n===== TOP 10 SUB-CATEGORIES BY SALES =====")
print(df.groupby("Sub.Category")["Sales"].sum().sort_values(ascending=False).head(10))

# =========================
# REGION ANALYSIS
# =========================
print("\n===== SALES BY REGION =====")
print(df.groupby("Region")["Sales"].sum().sort_values(ascending=False).head(10))

print("\n===== PROFIT BY REGION =====")
print(df.groupby("Region")["Profit"].sum().sort_values(ascending=False).head(10))

# =========================
# MARKET ANALYSIS
# =========================
print("\n===== SALES BY MARKET =====")
print(df.groupby("Market")["Sales"].sum().sort_values(ascending=False))

# =========================
# YEAR-WISE TREND
# =========================
print("\n===== YEAR-WISE SALES =====")
print(df.groupby("Year")["Sales"].sum())

print("\n===== YEAR-WISE PROFIT =====")
print(df.groupby("Year")["Profit"].sum())

# =========================
# MONTHLY SALES TREND
# =========================
print("\n===== MONTHLY SALES TREND =====")
print(df.groupby("Month_Year")["Sales"].sum().head(12))

# =========================
# SAVE CLEANED DATASET
# =========================
df.to_csv("outputs/cleaned_superstore.csv", index=False)
print("\n✅ Final cleaned dataset saved as outputs/cleaned_superstore.csv")