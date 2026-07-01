import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.spines.top"] = False
plt.rcParams["axes.spines.right"] = False

df = pd.read_csv("/home/claude/superstore_sample.csv", parse_dates=["Order Date"])
df["Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
df["Year"] = df["Order Date"].dt.year

ACCENT = "#2E5EAA"
ACCENT2 = "#E07A3F"
NEG = "#C0392B"
GREY = "#8C9196"

# ---------- Chart 1: Monthly Sales Trend (line chart - trend over time) ----------
monthly = df.groupby("Month")["Sales"].sum().reset_index()
fig, ax = plt.subplots(figsize=(9, 4.5))
ax.plot(monthly["Month"], monthly["Sales"], color=ACCENT, linewidth=2.2)
ax.fill_between(monthly["Month"], monthly["Sales"], color=ACCENT, alpha=0.08)
ax.set_title("Sales Trend: Steady Growth With Strong Holiday Peaks (2023–2025)", fontsize=12, fontweight="bold", loc="left")
ax.set_ylabel("Monthly Sales ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
ax.grid(axis="y", alpha=0.25)
peak = monthly.loc[monthly["Sales"].idxmax()]
ax.annotate(f"Peak: {peak['Month'].strftime('%b %Y')}\n${peak['Sales']:,.0f}",
            xy=(peak["Month"], peak["Sales"]), xytext=(-70, 20), textcoords="offset points",
            fontsize=9, color=ACCENT2, fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=ACCENT2))
fig.tight_layout()
fig.savefig("/home/claude/chart1_sales_trend.png", dpi=180)
plt.close(fig)

# ---------- Chart 2: Sales vs Profit by Category (bar chart - comparison) ----------
cat = df.groupby("Category")[["Sales", "Profit"]].sum().reindex(["Technology", "Office Supplies", "Furniture"])
fig, ax1 = plt.subplots(figsize=(9, 4.5))
x = range(len(cat))
bars = ax1.bar(x, cat["Sales"], color=ACCENT, width=0.5, label="Sales")
ax1.set_xticks(x)
ax1.set_xticklabels(cat.index, fontsize=10)
ax1.set_ylabel("Sales ($)")
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v/1000:.0f}K"))
ax2 = ax1.twinx()
colors_profit = [NEG if p < 0 else "#2E8B57" for p in cat["Profit"]]
ax2.scatter(x, cat["Profit"], color=colors_profit, s=140, zorder=5, label="Profit", edgecolor="white")
ax2.axhline(0, color=GREY, linewidth=0.8, linestyle="--")
ax2.set_ylabel("Profit ($)")
ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v/1000:.0f}K"))
for i, (s, p) in enumerate(zip(cat["Sales"], cat["Profit"])):
    ax2.annotate(f"${p:,.0f}", (i, p), textcoords="offset points", xytext=(0, 12 if p > 0 else -18),
                 ha="center", fontsize=9, fontweight="bold", color=colors_profit[i])
ax1.set_title("Furniture Drives Sales Volume but Loses Money", fontsize=12, fontweight="bold", loc="left")
fig.tight_layout()
fig.savefig("/home/claude/chart2_sales_vs_profit.png", dpi=180)
plt.close(fig)

# ---------- Chart 3: Discount vs Profit relationship (scatter) ----------
fig, ax = plt.subplots(figsize=(9, 4.5))
sample = df.sample(min(800, len(df)), random_state=1)
colors = sample["Category"].map({"Furniture": NEG, "Office Supplies": ACCENT2, "Technology": ACCENT})
ax.scatter(sample["Discount"], sample["Profit"], c=colors, alpha=0.5, s=22, edgecolor="none")
ax.axhline(0, color=GREY, linewidth=0.8)
ax.set_title("Discounts Above ~20% Consistently Erase Profit", fontsize=12, fontweight="bold", loc="left")
ax.set_xlabel("Discount Rate")
ax.set_ylabel("Profit ($)")
ax.xaxis.set_major_formatter(mticker.PercentFormatter(xmax=1))
from matplotlib.lines import Line2D
legend_elems = [Line2D([0], [0], marker='o', color='w', label=c, markerfacecolor=col, markersize=8)
                for c, col in [("Furniture", NEG), ("Office Supplies", ACCENT2), ("Technology", ACCENT)]]
ax.legend(handles=legend_elems, loc="lower left", frameon=False, fontsize=9)
fig.tight_layout()
fig.savefig("/home/claude/chart3_discount_vs_profit.png", dpi=180)
plt.close(fig)

# ---------- Chart 4: Profit by Sub-Category (horizontal bar, ranked - highlight top/bottom) ----------
sub = df.groupby("Sub-Category")["Profit"].sum().sort_values()
fig, ax = plt.subplots(figsize=(9, 5.5))
colors = [NEG if v < 0 else ACCENT for v in sub.values]
ax.barh(sub.index, sub.values, color=colors)
ax.axvline(0, color="black", linewidth=0.8)
ax.set_title("Bookcases & Tables Are the Biggest Profit Drains", fontsize=12, fontweight="bold", loc="left")
ax.set_xlabel("Total Profit ($)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v/1000:.0f}K"))
fig.tight_layout()
fig.savefig("/home/claude/chart4_subcategory_profit.png", dpi=180)
plt.close(fig)

# ---------- Chart 5: Sales share by Region (donut - part-to-whole, only 4 slices so ok) ----------
reg = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(6.5, 6))
colors5 = [ACCENT, ACCENT2, "#5B8C5A", GREY]
wedges, texts, autotexts = ax.pie(reg.values, labels=reg.index, autopct="%1.0f%%",
                                    startangle=90, colors=colors5, pctdistance=0.8,
                                    wedgeprops=dict(width=0.42, edgecolor="white"))
for t in autotexts:
    t.set_color("white")
    t.set_fontweight("bold")
ax.set_title("The West Region Leads Sales", fontsize=12, fontweight="bold")
fig.tight_layout()
fig.savefig("/home/claude/chart5_region_share.png", dpi=180)
plt.close(fig)

# ---------- Chart 6: Segment performance (grouped bar - Sales & Profit Margin) ----------
seg = df.groupby("Segment").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum")).reset_index()
seg["Margin"] = seg["Profit"] / seg["Sales"] * 100
fig, ax = plt.subplots(figsize=(9, 4.5))
bars = ax.bar(seg["Segment"], seg["Sales"], color=ACCENT, width=0.5)
ax.set_ylabel("Sales ($)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"${v/1000:.0f}K"))
ax.set_title("Consumer Segment Leads Sales, but Check Margins for the Real Picture", fontsize=12, fontweight="bold", loc="left")
for i, (s, m) in enumerate(zip(seg["Sales"], seg["Margin"])):
    ax.annotate(f"{m:.1f}% margin", (i, s), textcoords="offset points", xytext=(0, 8),
                ha="center", fontsize=9, color=GREY, fontweight="bold")
fig.tight_layout()
fig.savefig("/home/claude/chart6_segment.png", dpi=180)
plt.close(fig)

print("Charts created.")
print(cat)
print(reg)
print(seg)
