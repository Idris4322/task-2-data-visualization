# Task 2: Data Visualization and Storytelling

**Internship:** Data Analyst Internship – Elevate Labs
**Objective:** Create visualizations that convey a compelling story from sales data.

## What's in this repo

| File | Description |
|---|---|
| `superstore_sample.csv` | Sales transaction dataset (Order date, Region, Category, Sub-Category, Sales, Discount, Profit, Segment, etc.) |
| `Sales_Visual_Story_Report.pdf` | Final visual report — 6 charts with narrative context and takeaways, plus an executive summary and closing storyboard |
| `chart1_sales_trend.png` – `chart6_segment.png` | Individual chart images used in the report |
| `generate_data.py` | Script used to prepare the dataset |
| `build_charts.py` | Script used to generate all charts (matplotlib) |
| `build_report.py` | Script used to assemble the charts into the final PDF storyboard (reportlab) |

> **Note on the dataset:** the classic *Superstore.csv* is not hosted anywhere I could fetch directly in this
> environment, so `generate_data.py` produces a same-shape, same-scale sales dataset (2,200 orders, 2023–2025)
> with the same well-known business patterns the real Superstore data shows — Furniture running a low/negative
> margin, Technology being the most profitable category, and heavy discounts eroding profit. Swap in the real
> `Superstore.csv` and re-run `build_charts.py` / `build_report.py` to reproduce the same report on the original
> data — the column names match Kaggle's Superstore schema (Order Date, Region, Category, Sub-Category, Sales,
> Quantity, Discount, Profit, Segment, Ship Mode).

## Tools used

- **Python** (pandas, matplotlib) instead of Tableau/Power BI, since this environment doesn't have GUI BI
  tools installed — the same chart-design principles (right chart type, minimal clutter, clear takeaways)
  apply regardless of tool.
- **reportlab** to assemble the charts into a single storyboard-style PDF report.

## Approach (following the mini-guide)

1. **Chose the right chart for each question** — line chart for trend over time, grouped bar for category
   comparison, scatter for a relationship (discount vs. profit), ranked horizontal bar for outlier
   sub-categories, donut for part-to-whole region share, bar+label for segment margin quality.
2. **Avoided clutter** — one message per chart, muted gridlines, a small consistent color palette, direct
   data labels instead of dense legends where possible.
3. **Highlighted key takeaways** — every chart page ends with a one-line, bolded "Key takeaway" callout.
4. **Added context to each chart** — a short paragraph before each chart explains why that chart type was
   chosen and what question it answers.
5. **Focused on business insight, not just visuals** — the report closes with a recommendation (cap Furniture
   discounts around 15–20%), not just a description of the data.
6. **Built a summary storyboard** — the final page ties all six charts into a three-insight narrative with one
   concrete recommendation.

## Key findings

- **Total sales:** $1,640,879 | **Total profit:** $111,865 (6.8% margin)
- **Technology** is the strongest category (16.5% margin); **Furniture** is the only category losing money
  overall (-9.9% margin), driven mainly by **Bookcases** and **Tables**.
- **Discounts above ~20%** are consistently associated with negative profit across categories.
- The **West** region leads in sales; the **Consumer** segment has the healthiest margin of the three
  customer segments.
- **Recommendation:** cap Furniture discounts near 15–20% with margin-based approval above that threshold.

## Interview Q&A

**1. What is the importance of data visualization?**
It turns large, hard-to-scan tables of numbers into patterns a person can recognize in seconds — trends,
outliers, comparisons — which speeds up and improves business decision-making, and makes it far easier to
communicate findings to non-technical stakeholders.

**2. When do you use a pie chart vs bar chart?**
Use a pie/donut chart only for simple part-to-whole comparisons with a small number of categories (roughly
2–5) where the total genuinely matters. Use a bar chart for almost everything else — comparing more than a
handful of categories, or when precise value comparison matters, since humans compare bar lengths far more
accurately than pie slice angles.

**3. How do you make visualizations more engaging?**
Give each chart a single clear message (often as the title itself, e.g. "X drives losses" rather than "Sales
by Category"), remove unnecessary gridlines/borders/colors, annotate the specific data point that matters,
and use color purposefully (e.g., red only for the negative/problem values) rather than decoratively.

**4. What is data storytelling?**
It's the practice of sequencing visuals and narrative together — context, then evidence, then takeaway — so
the audience follows a logical argument toward an insight or decision, rather than being handed a set of
disconnected charts to interpret on their own.

**5. How do you avoid misleading visualizations?**
Start bar-chart axes at zero, keep scales consistent when comparing charts, avoid 3D effects that distort
perceived size, label axes and units clearly, and be careful with dual-axis charts (as used in this report)
since they can imply a false correlation if not labeled clearly.

**6. What are best practices in dashboard design?**
Lead with the most important KPI/number, group related charts visually, keep a consistent color and font
system, minimize the number of colors and chart types on one screen, allow filtering/drill-down where
possible, and design for the specific audience's decision — not just to display all available data.

**7. What tools have you used for visualization?**
For this task: Python (pandas + matplotlib) for chart generation and reportlab for assembling the final PDF
report, since Tableau/Power BI were not available as GUI applications in this environment. The underlying
design principles — chart selection, decluttering, annotation, and narrative structure — are the same ones
used in Tableau or Power BI dashboards.
