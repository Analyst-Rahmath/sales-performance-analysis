# ============================================
# Sales Revenue & Performance Analysis
# Author: Rahmath B.
# Business Problem: Identify revenue trends,
# top performers, regional gaps & growth ops
# Tools: Python, Pandas, Matplotlib, Seaborn
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── 1. LOAD & INSPECT DATA ────────────────
df = pd.read_csv('data/train.csv')

print("=" * 60)
print("SALES PERFORMANCE ANALYSIS — DATASET OVERVIEW")
print("=" * 60)
print(f"Total Orders: {len(df)}")
print(f"Columns: {df.shape[1]}")
print(f"Date Range: {df['Order Date'].min()} to {df['Order Date'].max()}")
print(f"Total Revenue: ${df['Sales'].sum():,.2f}")
print(f"Average Order Value: ${df['Sales'].mean():,.2f}")

# ── 2. DATA CLEANING ──────────────────────
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df['Ship Date'] = pd.to_datetime(df['Ship Date'], dayfirst=True)
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Month_Name'] = df['Order Date'].dt.strftime('%b')
df['Quarter'] = df['Order Date'].dt.quarter
df['Shipping_Days'] = (df['Ship Date'] - df['Order Date']).dt.days

print(f"\nMissing Values: {df.isnull().sum().sum()}")
print(f"Date Range: {df['Year'].min()} — {df['Year'].max()}")

# ── 3. REVENUE BY CATEGORY ────────────────
print("\n" + "=" * 60)
print("REVENUE BY CATEGORY")
print("=" * 60)
category_sales = df.groupby('Category')['Sales'].agg(['sum','count','mean'])
category_sales.columns = ['Total Revenue', 'Orders', 'Avg Order Value']
category_sales = category_sales.sort_values('Total Revenue', ascending=False)
print(category_sales.round(2))

# ── 4. REVENUE BY REGION ──────────────────
print("\n" + "=" * 60)
print("REVENUE BY REGION")
print("=" * 60)
region_sales = df.groupby('Region')['Sales'].agg(['sum','count','mean'])
region_sales.columns = ['Total Revenue', 'Orders', 'Avg Order Value']
region_sales = region_sales.sort_values('Total Revenue', ascending=False)
print(region_sales.round(2))

# ── 5. YEARLY REVENUE TREND ───────────────
print("\n" + "=" * 60)
print("YEARLY REVENUE TREND")
print("=" * 60)
yearly = df.groupby('Year')['Sales'].sum()
print(yearly.round(2))

# ── 6. TOP 10 PRODUCTS BY REVENUE ─────────
print("\n" + "=" * 60)
print("TOP 10 PRODUCTS BY REVENUE")
print("=" * 60)
top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)
print(top_products.round(2))

# ── 7. REVENUE BY SEGMENT ─────────────────
print("\n" + "=" * 60)
print("REVENUE BY CUSTOMER SEGMENT")
print("=" * 60)
segment_sales = df.groupby('Segment')['Sales'].agg(['sum','count','mean'])
segment_sales.columns = ['Total Revenue', 'Orders', 'Avg Order Value']
print(segment_sales.round(2))

# ── 8. SHIPPING MODE ANALYSIS ─────────────
print("\n" + "=" * 60)
print("SHIPPING MODE ANALYSIS")
print("=" * 60)
shipping = df.groupby('Ship Mode').agg(
    Orders=('Sales','count'),
    Total_Revenue=('Sales','sum'),
    Avg_Shipping_Days=('Shipping_Days','mean')
).round(2)
print(shipping)

# ── 9. TOP 10 STATES BY REVENUE ───────────
print("\n" + "=" * 60)
print("TOP 10 STATES BY REVENUE")
print("=" * 60)
state_sales = df.groupby('State')['Sales'].sum().sort_values(ascending=False).head(10)
print(state_sales.round(2))

# ── 10. MONTHLY REVENUE TREND ─────────────
print("\n" + "=" * 60)
print("MONTHLY REVENUE — LATEST YEAR")
print("=" * 60)
latest_year = df['Year'].max()
monthly = df[df['Year']==latest_year].groupby('Month')['Sales'].sum()
print(monthly.round(2))

# ══════════════════════════════════════════
# VISUALISATIONS
# ══════════════════════════════════════════

# ── VIZ 1 — Yearly Revenue Trend ──────────
plt.figure(figsize=(12,5))
yearly_data = df.groupby('Year')['Sales'].sum()
plt.plot(yearly_data.index, yearly_data.values, marker='o',
         linewidth=3, color='#2ecc71', markersize=8)
plt.fill_between(yearly_data.index, yearly_data.values, alpha=0.3, color='#2ecc71')
for x, y in zip(yearly_data.index, yearly_data.values):
    plt.annotate(f'${y:,.0f}', (x, y), textcoords="offset points",
                xytext=(0,10), ha='center', fontsize=10, fontweight='bold')
plt.title('Yearly Revenue Trend', fontsize=16, fontweight='bold')
plt.xlabel('Year')
plt.ylabel('Total Revenue ($)')
plt.tight_layout()
plt.savefig('visuals/yearly_revenue_trend.png')
plt.show()
print("Chart 1 saved!")

# ── VIZ 2 — Revenue by Category ───────────
plt.figure(figsize=(10,5))
cat_data = df.groupby('Category')['Sales'].sum().sort_values(ascending=True)
colors = ['#3498db', '#e74c3c', '#f39c12']
cat_data.plot(kind='barh', color=colors)
plt.title('Total Revenue by Category', fontsize=16, fontweight='bold')
plt.xlabel('Total Revenue ($)')
for i, v in enumerate(cat_data.values):
    plt.text(v + 1000, i, f'${v:,.0f}', va='center', fontweight='bold')
plt.tight_layout()
plt.savefig('visuals/revenue_by_category.png')
plt.show()
print("Chart 2 saved!")

# ── VIZ 3 — Revenue by Region ─────────────
plt.figure(figsize=(10,5))
region_data = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
colors = ['#9b59b6', '#3498db', '#2ecc71', '#e74c3c']
region_data.plot(kind='bar', color=colors)
plt.title('Total Revenue by Region', fontsize=16, fontweight='bold')
plt.xlabel('Region')
plt.ylabel('Total Revenue ($)')
plt.xticks(rotation=0)
for i, v in enumerate(region_data.values):
    plt.text(i, v + 1000, f'${v:,.0f}', ha='center', fontweight='bold', fontsize=9)
plt.tight_layout()
plt.savefig('visuals/revenue_by_region.png')
plt.show()
print("Chart 3 saved!")

# ── VIZ 4 — Monthly Revenue Heatmap ───────
plt.figure(figsize=(14,6))
df['Year'] = df['Order Date'].dt.year
df['Month_Num'] = df['Order Date'].dt.month
monthly_pivot = df.pivot_table(values='Sales', index='Year',
                                columns='Month_Num', aggfunc='sum')
monthly_pivot.columns = ['Jan','Feb','Mar','Apr','May','Jun',
                          'Jul','Aug','Sep','Oct','Nov','Dec']
sns.heatmap(monthly_pivot, annot=True, fmt=',.0f', cmap='YlOrRd',
            linewidths=0.5)
plt.title('Monthly Revenue Heatmap by Year', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('visuals/monthly_revenue_heatmap.png')
plt.show()
print("Chart 4 saved!")

# ── VIZ 5 — Top 10 Sub-Categories ─────────
plt.figure(figsize=(12,6))
subcat_data = df.groupby('Sub-Category')['Sales'].sum().sort_values(ascending=True)
colors = ['#e74c3c' if x == subcat_data.max() else '#3498db' for x in subcat_data.values]
subcat_data.plot(kind='barh', color=colors)
plt.title('Revenue by Sub-Category', fontsize=16, fontweight='bold')
plt.xlabel('Total Revenue ($)')
plt.tight_layout()
plt.savefig('visuals/revenue_by_subcategory.png')
plt.show()
print("Chart 5 saved!")

# ── VIZ 6 — Customer Segment Revenue ──────
plt.figure(figsize=(8,5))
seg_data = df.groupby('Segment')['Sales'].sum()
colors = ['#3498db', '#2ecc71', '#e74c3c']
plt.pie(seg_data.values, labels=seg_data.index, autopct='%1.1f%%',
        colors=colors, startangle=90)
plt.title('Revenue Distribution by Customer Segment',
          fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('visuals/revenue_by_segment.png')
plt.show()
print("Chart 6 saved!")

print("\n✅ Sales Performance Analysis Complete!")
print("All 6 charts saved to visuals folder.")

# ── EXPORT ENHANCED DATASET ───────────────
df['Shipping_Days'] = (df['Ship Date'] - df['Order Date']).dt.days

df['Sales_Band'] = pd.cut(df['Sales'],
                           bins=[0, 50, 200, 500, 100000],
                           labels=['Low (<$50)', 'Mid ($50-$200)',
                                   'High ($200-$500)', 'Very High (>$500)'])

df['Season'] = df['Month'].map({
    12: 'Winter', 1: 'Winter', 2: 'Winter',
    3: 'Spring', 4: 'Spring', 5: 'Spring',
    6: 'Summer', 7: 'Summer', 8: 'Summer',
    9: 'Fall', 10: 'Fall', 11: 'Fall'
})

df['Order_Year'] = df['Order Date'].dt.year
df['Order_Month'] = df['Order Date'].dt.month
df['Order_Quarter'] = df['Order Date'].dt.quarter

# Save enhanced dataset
df.to_csv('data/Sales_Enhanced.csv', index=False)
print("✅ Enhanced dataset saved as Sales_Enhanced.csv!")