import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")


# Exercise 1
region_rev = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values(by="revenue", ascending=False)
)

plt.figure(figsize=(8, 5))
plt.bar(
    region_rev["region"],
    region_rev["revenue"],
    color=["#1f77b4", "#4e79a7", "#76b7b2", "#a0cbe8"],
)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.close()



# Exercise 2
df["month"] = df["order_date"].dt.month
monthly_rev = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0.0)
)

avg_monthly_rev = monthly_rev.mean()
peak_month = int(monthly_rev.idxmax())
peak_month_rev = monthly_rev.max()
pct_above_avg = ((peak_month_rev - avg_monthly_rev) / avg_monthly_rev) * 100

plt.figure(figsize=(9, 5))
plt.plot(monthly_rev.index, monthly_rev.values, marker="o", linewidth=2, color="#1f77b4")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.close()


# Exercise 3
median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
print(f"Median order size: ${median_order:.2f}")
print(f"Mean order size: ${mean_order:.2f}")

plt.figure(figsize=(9, 5))
plt.hist(df["revenue"], bins=20, color="#2b8cbe", edgecolor="white")
plt.title("Distribution of Order Sizes")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.close()

cat_rev = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=True)
)

plt.figure(figsize=(9, 5))
plt.barh(cat_rev.index, cat_rev.values, color="#4c72b0")
plt.title("Total Revenue by Product Category")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product Category")
plt.ticklabel_format(style="plain", axis="x")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.close()


# EXERCISE 5
plt.figure(figsize=(8, 5))
sns.barplot(data=region_rev, x="region", y="revenue", palette="Blues_d")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()
plt.close()



# EXERCISE 6
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count"),
)
region_summary["avg_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)
print(region_summary.sort_values(by="total_revenue", ascending=False))
