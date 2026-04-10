# ============================================
# Sales Performance — SQL Business Analysis
# Author: Rahmath B.
# 10 Business Questions Answered via SQL
# ============================================

import pandas as pd
import sqlite3

# ── Load data into SQLite ─────────────────
df = pd.read_csv('data/train.csv')
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df['Ship Date'] = pd.to_datetime(df['Ship Date'], dayfirst=True)
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Quarter'] = df['Order Date'].dt.quarter
df['Shipping_Days'] = (df['Ship Date'] - df['Order Date']).dt.days

conn = sqlite3.connect(':memory:')
df.to_sql('sales', conn, index=False, if_exists='replace')

print("=" * 60)
print("SALES PERFORMANCE — SQL BUSINESS ANALYSIS")
print("=" * 60)

# ── Q1: Total Revenue & Orders ────────────
q1 = pd.read_sql_query("""
    SELECT
        COUNT(DISTINCT [Order ID]) as Total_Orders,
        COUNT(*) as Total_Items,
        ROUND(SUM(Sales), 2) as Total_Revenue,
        ROUND(AVG(Sales), 2) as Avg_Order_Value,
        ROUND(MAX(Sales), 2) as Highest_Sale
    FROM sales
""", conn)
print("\n📌 Q1: Overall Sales Summary")
print(q1.to_string(index=False))

# ── Q2: Revenue by Category ───────────────
q2 = pd.read_sql_query("""
    SELECT
        Category,
        COUNT(*) as Orders,
        ROUND(SUM(Sales), 2) as Total_Revenue,
        ROUND(AVG(Sales), 2) as Avg_Sale,
        ROUND(SUM(Sales) * 100.0 / (SELECT SUM(Sales) FROM sales), 2) as Revenue_Share_Pct
    FROM sales
    GROUP BY Category
    ORDER BY Total_Revenue DESC
""", conn)
print("\n📌 Q2: Revenue by Category")
print(q2.to_string(index=False))

# ── Q3: Revenue by Region ─────────────────
q3 = pd.read_sql_query("""
    SELECT
        Region,
        COUNT(*) as Orders,
        ROUND(SUM(Sales), 2) as Total_Revenue,
        ROUND(AVG(Sales), 2) as Avg_Sale,
        ROUND(SUM(Sales) * 100.0 / (SELECT SUM(Sales) FROM sales), 2) as Revenue_Share_Pct
    FROM sales
    GROUP BY Region
    ORDER BY Total_Revenue DESC
""", conn)
print("\n📌 Q3: Revenue by Region")
print(q3.to_string(index=False))

# ── Q4: YoY Revenue Growth ────────────────
q4 = pd.read_sql_query("""
    SELECT
        Year,
        ROUND(SUM(Sales), 2) as Total_Revenue,
        COUNT(DISTINCT [Order ID]) as Total_Orders
    FROM sales
    GROUP BY Year
    ORDER BY Year
""", conn)
print("\n📌 Q4: Year over Year Revenue")
print(q4.to_string(index=False))

# ── Q5: Top 10 Products by Revenue ────────
q5 = pd.read_sql_query("""
    SELECT
        [Product Name],
        Category,
        COUNT(*) as Times_Ordered,
        ROUND(SUM(Sales), 2) as Total_Revenue
    FROM sales
    GROUP BY [Product Name]
    ORDER BY Total_Revenue DESC
    LIMIT 10
""", conn)
print("\n📌 Q5: Top 10 Products by Revenue")
print(q5.to_string(index=False))

# ── Q6: Revenue by Customer Segment ───────
q6 = pd.read_sql_query("""
    SELECT
        Segment,
        COUNT(DISTINCT [Customer ID]) as Customers,
        COUNT(*) as Orders,
        ROUND(SUM(Sales), 2) as Total_Revenue,
        ROUND(AVG(Sales), 2) as Avg_Order_Value
    FROM sales
    GROUP BY Segment
    ORDER BY Total_Revenue DESC
""", conn)
print("\n📌 Q6: Revenue by Customer Segment")
print(q6.to_string(index=False))

# ── Q7: Top 10 States by Revenue ──────────
q7 = pd.read_sql_query("""
    SELECT
        State,
        Region,
        COUNT(*) as Orders,
        ROUND(SUM(Sales), 2) as Total_Revenue
    FROM sales
    GROUP BY State
    ORDER BY Total_Revenue DESC
    LIMIT 10
""", conn)
print("\n📌 Q7: Top 10 States by Revenue")
print(q7.to_string(index=False))

# ── Q8: Shipping Mode Performance ─────────
q8 = pd.read_sql_query("""
    SELECT
        [Ship Mode],
        COUNT(*) as Orders,
        ROUND(SUM(Sales), 2) as Total_Revenue,
        ROUND(AVG(Shipping_Days), 1) as Avg_Shipping_Days
    FROM sales
    GROUP BY [Ship Mode]
    ORDER BY Total_Revenue DESC
""", conn)
print("\n📌 Q8: Shipping Mode Performance")
print(q8.to_string(index=False))

# ── Q9: Quarterly Revenue Trend ───────────
q9 = pd.read_sql_query("""
    SELECT
        Year,
        Quarter,
        ROUND(SUM(Sales), 2) as Quarterly_Revenue,
        COUNT(DISTINCT [Order ID]) as Orders
    FROM sales
    GROUP BY Year, Quarter
    ORDER BY Year, Quarter
""", conn)
print("\n📌 Q9: Quarterly Revenue Trend")
print(q9.to_string(index=False))

# ── Q10: Revenue Leakage — Low Value Orders
q10 = pd.read_sql_query("""
    SELECT
        Category,
        [Sub-Category],
        COUNT(*) as Orders,
        ROUND(SUM(Sales), 2) as Total_Revenue,
        ROUND(AVG(Sales), 2) as Avg_Sale
    FROM sales
    WHERE Sales < 50
    GROUP BY Category, [Sub-Category]
    ORDER BY Orders DESC
    LIMIT 10
""", conn)
print("\n📌 Q10: Revenue Leakage — Low Value Orders (<$50)")
print(q10.to_string(index=False))

print("\n✅ SQL Analysis Complete — 10 Business Questions Answered!")
conn.close()