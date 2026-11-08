"""
BAN 6003 - Module 3 Regression Memo
Q2: Freight Value Prediction (linear regression)

Outcome:    freight_value (R$) charged per order item
Predictors: product weight (kg), product volume (liters), customer state (vs. Sao Paulo)

Data: Olist Brazilian E-Commerce CSVs, loaded into an in-memory SQLite
database so the data pull is a single reproducible SQL query.

Usage:
    python module3/freight_regression.py            # run from the repo root; reads data/raw
    python module3/freight_regression.py path/to/csv_folder
"""

import sqlite3
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

# ---------------------------------------------------------------------------
# 1. Load CSVs into SQLite
# ---------------------------------------------------------------------------
DATA_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data/raw")

TABLES = {
    "order_items": "olist_order_items_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "products": "olist_products_dataset.csv",
    "customers": "olist_customers_dataset.csv",
}

conn = sqlite3.connect(":memory:")
for table, filename in TABLES.items():
    path = DATA_DIR / filename
    if not path.exists():
        sys.exit(f"Missing file: {path}  (pass the CSV folder as an argument)")
    pd.read_csv(path).to_sql(table, conn, index=False)

# ---------------------------------------------------------------------------
# 2. SQL pull: one row per order item, delivered orders only
# ---------------------------------------------------------------------------
SQL = """
SELECT
    oi.order_id,
    oi.order_item_id,
    oi.freight_value,
    p.product_weight_g,
    p.product_length_cm,
    p.product_height_cm,
    p.product_width_cm,
    c.customer_state
FROM order_items oi
JOIN orders    o ON o.order_id    = oi.order_id
JOIN products  p ON p.product_id  = oi.product_id
JOIN customers c ON c.customer_id = o.customer_id
WHERE o.order_status = 'delivered'
"""

raw = pd.read_sql_query(SQL, conn)
print(f"Rows pulled by SQL:            {len(raw):,}")

# ---------------------------------------------------------------------------
# 3. Cleaning and transformations
# ---------------------------------------------------------------------------
dim_cols = ["product_weight_g", "product_length_cm",
            "product_height_cm", "product_width_cm"]

df = raw.dropna(subset=dim_cols + ["freight_value", "customer_state"])
print(f"Dropped (missing weight/size): {len(raw) - len(df):,}")

before = len(df)
df = df[(df[dim_cols] > 0).all(axis=1)]
print(f"Dropped (zero weight/size):    {before - len(df):,}")

# Business-friendly units
df = df.assign(
    weight_kg=df["product_weight_g"] / 1000,
    volume_l=(df["product_length_cm"] * df["product_height_cm"]
              * df["product_width_cm"]) / 1000,
)

print(f"Rows fitted (n):               {len(df):,}")
print()

# ---------------------------------------------------------------------------
# 4. Fit linear regression (Sao Paulo is the comparison state)
# ---------------------------------------------------------------------------
model = smf.ols(
    "freight_value ~ weight_kg + volume_l + C(customer_state, Treatment('SP'))",
    data=df,
).fit()

print(model.summary())
print()

# ---------------------------------------------------------------------------
# 5. Clean coefficient table for the memo
# ---------------------------------------------------------------------------
ci = model.conf_int()
table = pd.DataFrame({
    "estimate_R$": model.params,
    "std_error": model.bse,
    "ci_low": ci[0],
    "ci_high": ci[1],
    "p_value": model.pvalues,
})
table.index = (table.index
               .str.replace("C(customer_state, Treatment('SP'))[T.", "State ", regex=False)
               .str.replace("]", " vs SP", regex=False))

pd.set_option("display.width", 120)
print("COEFFICIENT TABLE (copy these numbers into the memo)")
print(table.round(3).to_string())
print()
print(f"n = {int(model.nobs):,}   R-squared = {model.rsquared:.3f}")
print(f"Average freight value = R$ {df['freight_value'].mean():.2f}")

# Coefficients rescaled to memo-friendly units
print()
print("Per 10 liters of volume:", round(model.params["volume_l"] * 10, 3),
      "R$  (95% CI", round(ci.loc["volume_l", 0] * 10, 3), "to",
      round(ci.loc["volume_l", 1] * 10, 3), ")")
