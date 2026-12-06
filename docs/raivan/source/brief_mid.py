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
                [("6", "STAGES"), ("16", "CATEGORIES"), ("183", "SUB-CATEGORIES"), ("4,174", "AUDIT TASKS")]]],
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

stage_h = ParagraphStyle("stage_h", parent=h3, textColor=NAVY, fontSize=10.4, spaceBefore=7, spaceAfter=1)
cats = ParagraphStyle("cats", parent=note, spaceAfter=3)
q = ParagraphStyle("q", parent=bullet, spaceAfter=2)
for n, name, _, catline, qs in STAGES:
    s += [KeepTogether([Paragraph(f"<font color='#B8923A'>STAGE {n}</font>  ·  {name.upper()}", stage_h),
                        Paragraph(f"Categories: {catline}", cats)]
                       + [Paragraph(x, q, bulletText="▪") for x in qs])]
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
     "4,174-task framework. Each audit finds new gaps and verifies that earlier ones were closed."),
]
mt = Table([[[Paragraph(a, cellh), Paragraph(f"<i>{b}</i>", ParagraphStyle('fr', parent=cell, textColor=MUTED))],
             Paragraph(c, cell)] for a, b, c in models], colWidths=[52 * mm, W - 2 * M - 52 * mm])
mt.setStyle(TS)
s += [KeepTogether([Paragraph("Three Engagement Models", h3), Paragraph(
    "Every model runs the full six-stage framework. What differs is how often the framework is re-run and who "
    "keeps it running.", body), mt])]
s += [Spacer(1, 5), KeepTogether(Paragraph(
    "Implementation costs (equipment, control rooms, manpower) are paid by the client directly to "
    "vendors and are not part of RAIVAN’s fee. Where required, we introduce and coordinate with "
    "reliable, vetted vendors. Fees are shared in a confidential discussion.", note))]

s += [KeepTogether(section("3. How Our Clients Benefit") + bullets([
    "<b>Every gap found before an adversary finds it.</b> 4,174 audit tasks cover the whole of your security, "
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
    "<b>Proof, not assumption (Assure).</b> Your security is tested, measured and re-checked, and every corrective "
    "action is tracked until it is closed.",
    "<b>Special Forces judgement at every step.</b> Every audit task is done by people trained to think like the "
    "adversary.",
    "<b>The depth you choose.</b> A one-time assessment, a resident executive, or periodic independent reviews, "
    "all on the same framework.",
    "<b>Privacy protected.</b> Discretion in every engagement. Client identities are never disclosed or used for "
    "promotion.",
]))]

