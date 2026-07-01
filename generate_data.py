import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

random.seed(42)
np.random.seed(42)

n = 2200

regions = ["West", "East", "Central", "South"]
region_weights = [0.32, 0.28, 0.22, 0.18]

states_by_region = {
    "West": ["California", "Washington", "Oregon", "Nevada", "Arizona", "Colorado"],
    "East": ["New York", "Pennsylvania", "New Jersey", "Massachusetts", "Virginia"],
    "Central": ["Texas", "Illinois", "Ohio", "Michigan", "Minnesota"],
    "South": ["Florida", "Georgia", "North Carolina", "Tennessee", "Alabama"],
}

categories = {
    "Furniture": ["Bookcases", "Chairs", "Tables", "Furnishings"],
    "Office Supplies": ["Binders", "Paper", "Storage", "Art", "Labels", "Fasteners", "Envelopes", "Supplies"],
    "Technology": ["Phones", "Machines", "Accessories", "Copiers"],
}

# category-level base price / margin behavior (mirrors well-known Superstore patterns:
# Furniture ~ low/negative margin, Office Supplies high volume/low value, Technology high value/high margin)
cat_profile = {
    "Furniture":       {"base_price": (60, 900),  "base_margin": 0.02, "margin_std": 0.18},
    "Office Supplies": {"base_price": (5, 120),    "base_margin": 0.18, "margin_std": 0.12},
    "Technology":      {"base_price": (50, 1800),  "base_margin": 0.22, "margin_std": 0.15},
}

segments = ["Consumer", "Corporate", "Home Office"]
segment_weights = [0.51, 0.30, 0.19]

ship_modes = ["Standard Class", "Second Class", "First Class", "Same Day"]
ship_weights = [0.60, 0.19, 0.15, 0.06]

start_date = datetime(2023, 1, 1)
end_date = datetime(2025, 12, 31)
date_range_days = (end_date - start_date).days

rows = []
order_counter = 1000

for i in range(n):
    region = random.choices(regions, weights=region_weights)[0]
    state = random.choice(states_by_region[region])
    category = random.choices(list(categories.keys()), weights=[0.22, 0.60, 0.18])[0]
    sub_category = random.choice(categories[category])
    segment = random.choices(segments, weights=segment_weights)[0]
    ship_mode = random.choices(ship_modes, weights=ship_weights)[0]

    # seasonality: higher order volume Nov-Dec (holiday), slight dip Jan-Feb
    day_offset = random.randint(0, date_range_days)
    order_date = start_date + timedelta(days=day_offset)
    month = order_date.month
    seasonal_boost = 1.4 if month in (11, 12) else (0.85 if month in (1, 2) else 1.0)

    profile = cat_profile[category]
    unit_price = np.random.uniform(*profile["base_price"])
    quantity = np.random.choice([1, 2, 3, 4, 5, 6], p=[0.35, 0.25, 0.18, 0.12, 0.07, 0.03])

    # discounting: Furniture & Office Supplies discounted more often/heavily than Technology
    if category == "Furniture":
        discount = np.random.choice([0, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5], p=[0.15, 0.15, 0.15, 0.2, 0.15, 0.1, 0.1])
    elif category == "Office Supplies":
        discount = np.random.choice([0, 0.1, 0.2, 0.3, 0.4], p=[0.35, 0.25, 0.2, 0.12, 0.08])
    else:
        discount = np.random.choice([0, 0.1, 0.2, 0.3], p=[0.55, 0.25, 0.15, 0.05])

    sales = round(unit_price * quantity * seasonal_boost * (1 - discount * 0.3), 2)

    margin = np.random.normal(profile["base_margin"], profile["margin_std"])
    # discount erodes margin heavily (mirrors real Superstore relationship)
    margin = margin - discount * 0.6
    profit = round(sales * margin, 2)

    order_counter += 1
    order_id = f"US-{order_date.year}-{order_counter}"

    rows.append({
        "Order ID": order_id,
        "Order Date": order_date.strftime("%Y-%m-%d"),
        "Ship Mode": ship_mode,
        "Segment": segment,
        "Region": region,
        "State": state,
        "Category": category,
        "Sub-Category": sub_category,
        "Sales": sales,
        "Quantity": int(quantity),
        "Discount": discount,
        "Profit": profit,
    })

df = pd.DataFrame(rows)
df.to_csv("/home/claude/superstore_sample.csv", index=False)
print(df.shape)
print(df.head())
print(df.groupby("Category")[["Sales","Profit"]].sum())
