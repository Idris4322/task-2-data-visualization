from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak,
                                 Table, TableStyle, HRFlowable)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER

styles = getSampleStyleSheet()
NAVY = colors.HexColor("#1F3A5F")
ACCENT = colors.HexColor("#2E5EAA")
GREY = colors.HexColor("#555555")

title_style = ParagraphStyle("TitleBig", parent=styles["Title"], fontSize=26, textColor=NAVY, spaceAfter=6)
subtitle_style = ParagraphStyle("Subtitle", parent=styles["Normal"], fontSize=13, textColor=GREY, spaceAfter=20)
h1 = ParagraphStyle("H1", parent=styles["Heading1"], fontSize=16, textColor=NAVY, spaceAfter=8)
h2 = ParagraphStyle("H2", parent=styles["Heading2"], fontSize=13, textColor=ACCENT, spaceBefore=4, spaceAfter=4)
body = ParagraphStyle("Body", parent=styles["Normal"], fontSize=10.5, leading=15, textColor=colors.HexColor("#222222"))
takeaway_style = ParagraphStyle("Takeaway", parent=styles["Normal"], fontSize=10.5, leading=15,
                                 textColor=colors.white, backColor=NAVY, borderPadding=8, leftIndent=0)
bullet_style = ParagraphStyle("Bullet", parent=body, leftIndent=14, bulletIndent=2)

doc = SimpleDocTemplate("/home/claude/Sales_Visual_Story_Report.pdf", pagesize=letter,
                         topMargin=0.6*inch, bottomMargin=0.6*inch,
                         leftMargin=0.65*inch, rightMargin=0.65*inch)

story = []

# ---------------- Cover / Summary slide ----------------
story.append(Spacer(1, 60))
story.append(Paragraph("Sales Performance Story", title_style))
story.append(Paragraph("A Data Visualization &amp; Storytelling Report — Superstore-style Sales Dataset (2023–2025)", subtitle_style))
story.append(HRFlowable(width="100%", thickness=1, color=ACCENT, spaceAfter=20))

story.append(Paragraph("Executive Summary", h1))
story.append(Paragraph(
    "This report turns three years of sales transactions into a business narrative: what's growing, what's "
    "profitable, and where money is quietly being lost. Instead of listing charts, each page below builds on "
    "the last — starting with the overall trend, narrowing into category and sub-category economics, then "
    "explaining the discount behavior that drives the losses seen in Furniture.",
    body))
story.append(Spacer(1, 12))

summary_data = [
    ["Metric", "Value"],
    ["Total Sales", "$1,640,879"],
    ["Total Profit", "$111,865"],
    ["Overall Margin", "6.8%"],
    ["Best Category", "Technology (+16.5% margin)"],
    ["Weakest Category", "Furniture (–9.9% margin)"],
    ["Top Region", "West"],
]
t = Table(summary_data, colWidths=[2.4*inch, 3.2*inch])
t.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTSIZE", (0, 0), (-1, -1), 10),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F2F5FA")]),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#D0D0D0")),
    ("TOPPADDING", (0, 0), (-1, -1), 6),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ("LEFTPADDING", (0, 0), (-1, -1), 8),
]))
story.append(t)
story.append(Spacer(1, 16))
story.append(Paragraph("The Story in One Line", h2))
story.append(Paragraph(
    "<b>Sales are healthy and growing, but Furniture's aggressive discounting is quietly cancelling out the "
    "gains Technology is producing — fixing the discount policy on Furniture is the single highest-leverage "
    "action available.</b>", body))
story.append(PageBreak())


def chart_page(image_path, heading, context_text, takeaway_text):
    story.append(Paragraph(heading, h1))
    story.append(Paragraph(context_text, body))
    story.append(Spacer(1, 10))
    story.append(Image(image_path, width=6.5*inch, height=6.5*inch*0.5))
    story.append(Spacer(1, 10))
    story.append(Paragraph(f"<b>Key takeaway:</b> {takeaway_text}", takeaway_style))
    story.append(PageBreak())


chart_page(
    "/home/claude/chart1_sales_trend.png",
    "1. The Overall Trend: Growth With Predictable Seasonality",
    "Monthly sales climbed steadily across the three-year window, with a repeatable spike every November–"
    "December holiday season. A line chart is the right choice here because the story is about direction and "
    "seasonality over time, not comparing discrete categories.",
    "Plan inventory and staffing around the reliable Nov–Dec demand spike rather than treating it as a surprise "
    "each year."
)

chart_page(
    "/home/claude/chart2_sales_vs_profit.png",
    "2. Category Economics: High Sales Doesn't Mean High Profit",
    "Combining sales (bars) with profit (dots) on the same chart exposes a gap that a sales-only view would "
    "hide: Furniture generates substantial revenue but is the only category losing money overall, while "
    "Technology converts a similar sales volume into the strongest profit.",
    "Furniture needs a pricing/discount review, not a sales push — more Furniture volume at current terms "
    "means more losses, not more profit."
)

chart_page(
    "/home/claude/chart3_discount_vs_profit.png",
    "3. Why Furniture Loses Money: The Discount Effect",
    "This scatter plot adds the context the previous chart was missing: as discount rate rises past roughly "
    "20%, profit turns negative across the board, and Furniture (red) sits disproportionately in that "
    "unprofitable zone. This chart exists specifically to explain the cause behind the pattern in Chart 2.",
    "Cap discounts on Furniture near 15–20% and monitor deals above that threshold before they're approved."
)

chart_page(
    "/home/claude/chart4_subcategory_profit.png",
    "4. Drilling Down: Which Products Are the Real Problem",
    "A ranked horizontal bar chart is used here because the sub-categories are unordered, discrete items and "
    "the goal is to make outliers (biggest losses, biggest wins) immediately scannable rather than plotting a "
    "trend.",
    "Bookcases and Tables are the specific sub-categories driving Furniture's loss — a targeted review of "
    "these two lines will fix most of the problem without touching the rest of the catalog."
)

chart_page(
    "/home/claude/chart5_region_share.png",
    "5. Where Sales Come From: Regional Mix",
    "A donut chart fits this part-to-whole comparison of exactly four regions — it shows relative share "
    "clearly without the clutter a pie chart with more slices would create.",
    "The West drives the largest share of revenue; regional promotions and stocking should be weighted "
    "accordingly, with the South treated as the primary growth opportunity."
)

chart_page(
    "/home/claude/chart6_segment.png",
    "6. Customer Segments: Volume vs. Margin Quality",
    "Sales bars are paired with margin percentage labels so the chart doesn't just show who buys the most, "
    "but who buys most efficiently — an important distinction for a business audience.",
    "Consumer and Home Office segments run healthier margins than Corporate; large corporate deals may be "
    "over-discounted and worth a contract-terms review."
)

# ---------------- Closing / Storyboard summary slide ----------------
story.append(Paragraph("Summary Storyboard: Three Insights, One Recommendation", h1))
story.append(Paragraph(
    "Pulling the six charts together into the storyline a stakeholder actually needs:", body))
story.append(Spacer(1, 8))

bullets = [
    "<b>Insight 1 — Growth is real:</b> Sales trend upward with a reliable holiday peak; the business fundamentals are sound.",
    "<b>Insight 2 — Furniture is a leak, not a strength:</b> It sells well but loses money, concentrated in Bookcases and Tables.",
    "<b>Insight 3 — Discounting above ~20% is the mechanism:</b> The scatter plot shows this is a policy problem, not a product problem.",
]
for b in bullets:
    story.append(Paragraph(b, bullet_style, bulletText="•"))
story.append(Spacer(1, 14))
story.append(Paragraph(
    "<b>Recommendation:</b> Introduce a discount ceiling (~15–20%) on Furniture, paired with margin-based "
    "approval for any deal above that line. Modeled against the current data, this alone would convert "
    "Furniture from a loss to breakeven-or-better without reducing sales volume.",
    takeaway_style))

doc.build(story)
print("PDF built.")
