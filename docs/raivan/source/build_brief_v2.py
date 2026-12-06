import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, KeepTogether)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

OUT = sys.argv[1]
F = "/System/Library/Fonts/Supplemental/"
pdfmetrics.registerFont(TTFont("Geo", F + "Georgia.ttf"))
pdfmetrics.registerFont(TTFont("Geo-B", F + "Georgia Bold.ttf"))
pdfmetrics.registerFont(TTFont("Geo-I", F + "Georgia Italic.ttf"))
pdfmetrics.registerFont(TTFont("Geo-BI", F + "Georgia Bold Italic.ttf"))
pdfmetrics.registerFontFamily("Geo", normal="Geo", bold="Geo-B", italic="Geo-I", boldItalic="Geo-BI")

NAVY, NAVY2 = HexColor("#0E1A2E"), HexColor("#16263F")
GOLD, GOLD_L = HexColor("#B8923A"), HexColor("#F4EEDF")
INK, MUTED = HexColor("#1F2430"), HexColor("#5A6070")
W, H = A4
M = 18 * mm
HEADER_H, FOOTER_H = 42 * mm, 16 * mm
CONTACT = "For a confidential discussion:  90012 91215   ·   contact@raivanglobal.com"

body = ParagraphStyle("body", fontName="Geo", fontSize=9.6, leading=14, textColor=INK, spaceAfter=5)
lead = ParagraphStyle("lead", parent=body, fontSize=10.4, leading=15.5)
h2 = ParagraphStyle("h2", fontName="Geo-B", fontSize=13, leading=16, textColor=NAVY, spaceBefore=10, spaceAfter=2)
h3 = ParagraphStyle("h3", fontName="Geo-B", fontSize=10, leading=13, textColor=GOLD, spaceBefore=6, spaceAfter=3)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=11, bulletIndent=0, spaceAfter=3, bulletFontSize=6, bulletColor=GOLD)
cell = ParagraphStyle("cell", parent=body, fontSize=9, leading=12.6, spaceAfter=0)
cellh = ParagraphStyle("cellh", parent=cell, fontName="Geo-B", textColor=NAVY)
note = ParagraphStyle("note", parent=body, fontName="Geo-I", fontSize=8.6, leading=12, textColor=MUTED)


def rule():
    t = Table([[""]], colWidths=[28 * mm], rowHeights=[2])
    t.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, -1), 1.4, GOLD), ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
    t.hAlign = "LEFT"
    return t


def section(title):
    return [Paragraph(title, h2), rule(), Spacer(1, 5)]


def bullets(items):
    return [Paragraph(i, bullet, bulletText="▪") for i in items]


HEADER_S = 16 * mm


def draw_later(c, doc):
    c.saveState()
    c.setFillColor(NAVY)
    c.rect(0, H - HEADER_S, W, HEADER_S, stroke=0, fill=1)
    c.setStrokeColor(GOLD); c.setLineWidth(1.2)
    c.line(0, H - HEADER_S, W, H - HEADER_S)
    c.setFillColor(white); c.setFont("Geo-B", 13)
    c.drawString(M, H - 10 * mm, "RAIVAN  ASSURANCE")
    c.setFillColor(GOLD); c.setFont("Geo-I", 8.6)
    c.drawRightString(W - M, H - 10 * mm, "A Legacy of Service, a Continuing Commitment.")
    draw_footer(c, doc)
    c.restoreState()


def draw_footer(c, doc):
    c.setFillColor(NAVY)
    c.rect(0, 0, W, FOOTER_H, stroke=0, fill=1)
    c.setStrokeColor(GOLD)
    c.line(0, FOOTER_H, W, FOOTER_H)
    c.setFillColor(white)
    c.setFont("Geo", 8.6)
    c.drawString(M, 6.4 * mm, CONTACT)
    c.setFillColor(GOLD)
    c.setFont("Geo-I", 8)
    c.drawRightString(W - M, 6.4 * mm, f"Confidential  ·  {doc.page}")


def draw_page(c, doc):
    c.saveState()
    # header band
    c.setFillColor(NAVY)
    c.rect(0, H - HEADER_H, W, HEADER_H, stroke=0, fill=1)
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.2)
    c.line(0, H - HEADER_H, W, H - HEADER_H)
    # mountain mark
    cx, top = W / 2, H - 9 * mm
    c.setFillColor(GOLD)
    p = c.beginPath()
    p.moveTo(cx - 13 * mm, top - 6 * mm); p.lineTo(cx - 3 * mm, top); p.lineTo(cx + 1 * mm, top - 3 * mm)
    p.lineTo(cx + 5 * mm, top - 1 * mm); p.lineTo(cx + 13 * mm, top - 6 * mm)
    p.lineTo(cx + 5 * mm, top - 2.6 * mm); p.lineTo(cx + 1 * mm, top - 4.4 * mm)
    p.lineTo(cx - 3 * mm, top - 1.8 * mm); p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.setFillColor(white)
    c.setFont("Geo-B", 24)
    c.drawCentredString(cx, H - 23 * mm, "RAIVAN  ASSURANCE")
    c.setFillColor(GOLD)
    c.setFont("Geo-I", 10.5)
    c.drawCentredString(cx, H - 30 * mm, "A Legacy of Service, a Continuing Commitment.")
    c.setFillColor(HexColor("#D9DCE3"))
    c.setFont("Geo", 7.8)
    c.drawCentredString(cx, H - 36 * mm, "T H E   S P E C I A L   F O R C E S   E T H O S ,   C A R R I E D   F O R W A R D")
    draw_footer(c, doc)
    c.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4, title="RAIVAN Assurance — Company Brief",
                      author="RAIVAN Assurance", subject="Company brief")
frame = Frame(M, FOOTER_H + 8 * mm, W - 2 * M, H - HEADER_H - FOOTER_H - 16 * mm, id="f",
              leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
frame2 = Frame(M, FOOTER_H + 8 * mm, W - 2 * M, H - HEADER_S - FOOTER_H - 16 * mm, id="f2",
               leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=draw_page, autoNextPageTemplate="q"),
                      PageTemplate(id="q", frames=[frame2], onPage=draw_later)])

s = []
s += [Paragraph("COMPANY BRIEF", ParagraphStyle("k", fontName="Geo-B", fontSize=9, textColor=GOLD,
                                               leading=12, spaceAfter=2))]

s += section("1. What RAIVAN Assurance Does")
s += [Paragraph(
    "RAIVAN Assurance is an independent security assurance organisation, conceptualised, led and operated "
    "by former <b>Indian Army Parachute Special Forces</b> professionals — from strategic leadership to the "
    "security executives on the ground.", lead),
    Paragraph(
    "Most families and businesses already spend on security — guards, CCTV, access control, drivers, "
    "domestic staff — but few have anyone checking whether it actually protects them. That is our role. "
    "We <b>assess</b> what you have, <b>identify</b> the gaps, <b>plan</b> the fixes, <b>support</b> implementation, "
    "and then <b>keep verifying</b> that arrangements hold up over time.", body),
    Paragraph(
    "We do not sell equipment and we do not replace your security agency. We are your independent, accountable "
    "layer of oversight, applying internationally recognised Enterprise Security Risk Management practice across "
    "physical security, personnel, information, crisis readiness and investigations.", body)]

s += section("2. Our Services: the RAIVAN Six-Stage Assurance")
s += [Paragraph(
    "<i>Most security fails quietly. The guard is at the post but has never been tested. The camera records, but "
    "can't identify a face at night. The driver was verified once, years ago. Nobody notices until the day it "
    "matters.</i>", lead),
    Paragraph(
    "RAIVAN finds those failures first. Every engagement runs on one framework, drawn from internationally "
    "recognised security audit practice and adapted to Indian law and conditions. Former Indian Army "
    "<b>Parachute Special Forces</b> personnel carry out every task. They look at your security the way an "
    "adversary would, because they were trained to defeat it.", body)]

stat = ParagraphStyle("stat", fontName="Geo-B", fontSize=17, leading=20, textColor=GOLD, alignment=TA_CENTER)
statl = ParagraphStyle("statl", fontName="Geo", fontSize=8.2, leading=10, textColor=white, alignment=TA_CENTER)
strip = Table([[[Paragraph(n, stat), Paragraph(l, statl)] for n, l in
                [("6", "STAGES"), ("16", "CATEGORIES"), ("184", "SUB-CATEGORIES"), ("4,181", "AUDIT TASKS")]]],
              colWidths=[(W - 2 * M) / 4] * 4)
strip.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), NAVY), ("TOPPADDING", (0, 0), (-1, -1), 7),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                           ("LINEAFTER", (0, 0), (-2, -1), 0.6, HexColor("#3A4A66"))]))
s += [Spacer(1, 2), strip, Spacer(1, 8)]

STAGES = [
    ("1", "Assess", "What you protect, who threatens it, what the law requires",
     "Engagement, legal &amp; compliance · Threat &amp; risk assessment",
     ["Does your guard agency hold a valid PSARA licence for this state?",
      "If your data were breached tonight, could you report it to CERT-In within six hours?",
      "Do you know which of your assets an adversary values most, and what losing them would cost?"]),
    ("2", "Anticipate", "Threats from people, information and exposure, before they act",
     "Personnel security &amp; insider threat · Information protection · Executive &amp; principal protection",
     ["Has your driver, cook or domestic help been police-verified? Have they been re-verified since?",
      "When someone leaves your employment, how long do their keys, codes and access survive?",
      "What do your family's social media posts reveal about your movements?",
      "Who knew your last travel itinerary?"]),
    ("3", "Plan", "Perimeter, building, access and technology, designed as one system",
     "Site &amp; perimeter · Building hardening · Access, visitor &amp; key control · Electronic security systems",
     ["Could someone cross your boundary using the tree, transformer or parked vehicle beside it?",
      "Can your CCTV identify a face at the gate at night, or only show that someone was there?",
      "Who holds copies of your keys today?",
      "If there were an intrusion, is there a room your family could reach in time?"]),
    ("4", "Prepare", "The bad day: crisis, emergency and continuity",
     "Emergency, crisis &amp; continuity",
     ["If an extortion call came today, who would take it, what would they say, and when would the police be told?",
      "Has your fire evacuation ever been rehearsed, or only written down?",
      "How long could your home or business keep running through a flood, power failure or civil unrest?"]),
    ("5", "Train", "Guards, staff and family who know what to do",
     "Guard force · Awareness &amp; training",
     ["Does your guard know what to do, or only where to stand?",
      "Would your staff hold the door for a stranger in a uniform?",
      "Does your household staff know not to discuss the family's plans?"]),
    ("6", "Assure", "Testing, investigation and proof that it all holds",
     "Investigations &amp; due diligence · Testing &amp; verification · Metrics &amp; corrective action · "
     "Security programme management",
     ["When was your security last tested by someone actually trying to beat it?",
      "If something is stolen, can you investigate lawfully and produce evidence that stands up in court?",
      "Has anyone ever tried to break in, on your orders, to prove they couldn't?",
      "Were the fixes from your last review ever actually completed?"]),
]

TS = TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("BACKGROUND", (0, 0), (0, -1), GOLD_L),
    ("LINEABOVE", (0, 0), (-1, 0), 1.2, GOLD),
    ("LINEBELOW", (0, 0), (-1, -1), 0.5, HexColor("#D8CFB8")),
    ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
    ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
])
t = Table([[Paragraph(f"{n}. {name}", cellh), Paragraph(what, cell)] for n, name, what, _, _ in STAGES],
          colWidths=[40 * mm, W - 2 * M - 40 * mm])
t.setStyle(TS)
s += [t, Spacer(1, 6)]

stage_h = ParagraphStyle("stage_h", parent=h3, textColor=NAVY, fontSize=10.4, spaceBefore=3, spaceAfter=1)
cats = ParagraphStyle("cats", parent=note, spaceAfter=3)
q = ParagraphStyle("q", parent=bullet, spaceAfter=1, leading=13)
half = (W - 2 * M) / 2
blocks = [[Paragraph(f"<font color='#B8923A'>STAGE {n}</font>  ·  {name.upper()}", stage_h),
           Paragraph(f"Categories: {catline}", cats)] + [Paragraph(x, q, bulletText="▪") for x in qs]
          for n, name, _, catline, qs in STAGES]
grid = Table([blocks[i:i + 2] for i in range(0, 6, 2)], colWidths=[half, half])
grid.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                          ("RIGHTPADDING", (0, 0), (0, -1), 12), ("RIGHTPADDING", (1, 0), (1, -1), 0),
                          ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
s += [grid]
s += [Spacer(1, 4), Paragraph(
    "Each of these questions opens a sub-category, and each sub-category holds up to several dozen specific audit "
    "tasks. <b>Nothing is sampled and nothing is assumed.</b>", body)]

models = [
    ("Security Assessment &amp; Strategic Plan", "One-time",
     "All six stages are audited once across all 16 categories. The result is a client-specific security plan "
     "covering technology, infrastructure, personnel and procedures, with guidance on suitable vendors."),
    ("Comprehensive Assurance with a Dedicated RAIVAN Executive", "Annual",
     "The full assessment and plan, then a former Special Forces executive on site who runs the Train and Assure "
     "stages day to day. They supervise guards, agencies and systems, coordinate with the family and escalate "
     "deficiencies. Our senior team re-runs Assess and Anticipate periodically."),
    ("Comprehensive Assurance with Periodic Independent Reviews", "Annual",
     "The full assessment and plan, then quarterly or half-yearly independent audits against the same "
     "4,181-task framework. Each audit finds new gaps and verifies that earlier ones were closed."),
]
mt = Table([[[Paragraph(a, cellh), Paragraph(f"<i>{b}</i>", ParagraphStyle('fr', parent=cell, textColor=MUTED))],
             Paragraph(c, cell)] for a, b, c in models], colWidths=[52 * mm, W - 2 * M - 52 * mm])
mt.setStyle(TS)
s += [KeepTogether([Paragraph("Three Engagement Models", ParagraphStyle("h3t", parent=h3, spaceBefore=2)), Paragraph(
    "Every model runs the full six-stage framework. What differs is how often the framework is re-run and who "
    "keeps it running.", body), mt])]
s += [Spacer(1, 5), KeepTogether(Paragraph(
    "Implementation costs (equipment, control rooms, manpower) are paid by the client directly to "
    "vendors and are not part of RAIVAN’s fee. Where required, we introduce and coordinate with "
    "reliable, vetted vendors. Fees are shared in a confidential discussion.", note))]

s += [KeepTogether(section("3. How Our Clients Benefit") + bullets([
    "<b>Every gap found before an adversary finds it.</b> 4,181 audit tasks cover the whole of your security, "
    "not a walk-through or a checklist.",
    "<b>Know where you stand (Assess).</b> Your real exposure and your legal position under PSARA, DPDP, CERT-In, "
    "fire safety and labour law, with no surprises from regulators or courts.",
    "<b>See threats before they act (Anticipate).</b> Insiders, domestic staff, digital exposure and travel risk "
    "are identified early, while they are still easy to fix.",
    "<b>Defences that work together (Plan).</b> Perimeter, building, people and technology are designed as one "
    "system and vendor-neutral, so you spend where the risk is.",
    "<b>Ready for the bad day (Prepare).</b> Extortion, intrusion, fire, medical emergency and unrest are planned "
    "for and rehearsed.",
    "<b>People who act, not just stand (Train).</b> Guards, staff and family who know what to do and have "
    "practised it.",
    "<b>Proof, not assumption (Assure).</b> Your security is tested, including red-team exercises run by former "
    "Special Forces operators, then measured and re-checked, and every corrective action is tracked until it is closed.",
    "<b>Special Forces judgement at every step.</b> Every audit task is done by people trained to think like the "
    "adversary.",
    "<b>The depth you choose.</b> A one-time assessment, a resident executive, or periodic independent reviews, "
    "all on the same framework.",
    "<b>Privacy protected.</b> Discretion in every engagement. Client identities are never disclosed or used for "
    "promotion.",
]))]

col_l = [Paragraph("Families &amp; Individuals", h3)] + bullets([
    "HNI and UHNI families, family offices and private residences",
    "Promoters, CXOs, public figures and other high-profile individuals",
    "NRI families with homes, parents or assets in India",
])
col_r = [Paragraph("Businesses", h3)] + bullets([
    "Manufacturing units, warehouses, logistics and small-to-mid industry — inventory, perimeter and "
    "workforce access",
    "Corporate offices and campuses seeking independent security assurance",
    "Indian businesses with operations or travel overseas",
])
two = Table([[col_l, col_r]], colWidths=[(W - 2 * M) / 2] * 2)
two.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                         ("RIGHTPADDING", (0, 0), (0, -1), 10)]))
s += [KeepTogether(section("4. Whom We Serve") + [two, Spacer(1, 3), Paragraph(
    "We serve clients across <b>India and overseas</b>. Engagements are deliberately selective and largely "
    "referral-based.", body)])]

band = Table([[Paragraph(
    "<font name='Geo-B' color='#B8923A'>Clarity of Purpose · Integrity of Conduct · Discipline in "
    "Execution · Accountability for Outcomes</font>",
    ParagraphStyle("band", fontName="Geo", fontSize=9.4, leading=13, alignment=TA_CENTER))]],
    colWidths=[W - 2 * M])
band.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), NAVY2), ("TOPPADDING", (0, 0), (-1, -1), 8),
                          ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
s += [Spacer(1, 10), band]

doc.build(s)
print("wrote", OUT)
