from argparse import ArgumentParser
from pathlib import Path

from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

parser = ArgumentParser(description="Build the seven-page US Letter facilitator packet.")
parser.add_argument("--font-dir", type=Path, default=Path("/usr/share/fonts/truetype/dejavu"),
                    help="Directory containing DejaVuSans.ttf and DejaVuSans-Bold.ttf")
font_dir = parser.parse_args().font_dir
pdfmetrics.registerFont(TTFont("GuideSans", f"{font_dir}/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("GuideSans-Bold", f"{font_dir}/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("GuideSans", normal="GuideSans", bold="GuideSans-Bold")

destination = Path(__file__).resolve().with_name("verify-before-you-relay.pdf")
pdf = canvas.Canvas(str(destination), pagesize=letter, invariant=1)
pdf.setTitle("Verify Before You Relay — Facilitator Guide")
ink = HexColor("#192627")
accent = HexColor("#214C48")
muted = HexColor("#445656")
rule = HexColor("#8C9998")
tint = HexColor("#EFF4F3")
left, right = 44, 568

def label(text, x, y, size=9, color=accent):
    pdf.setFillColor(color)
    pdf.setFont("GuideSans-Bold", size)
    pdf.drawString(x, y, text)

def para(text, x, top, width=524, size=11.5, lead=16, color=ink, font="GuideSans"):
    p = Paragraph(text, ParagraphStyle("body", fontName=font, fontSize=size, leading=lead, textColor=color))
    _, height = p.wrap(width, 792)
    p.drawOn(pdf, x, top - height)
    return top - height

def line(x1, y1, x2, y2, dashed=False):
    pdf.setLineWidth(0.65)
    pdf.setStrokeColor(rule)
    pdf.setDash(4, 3) if dashed else pdf.setDash()
    pdf.line(x1, y1, x2, y2)
    pdf.setDash()

def header(num, section, title, subtitle):
    label(section, left, 750)
    label(title, left, 709, 31, ink)
    para(subtitle, left, 694, size=11.5)
    line(left, 660, right, 660)
    line(left, 47, right, 47)
    label("VERIFY BEFORE YOU RELAY   /   COM-002 + COM-007", left, 29, 8, muted)
    label(f"{num} / 7", 544, 29, 8, muted)

def heading(text, top):
    label(text, left, top - 13, 14, ink)
    return top - 23

def box(x, top, width, height):
    pdf.setFillColor(tint)
    pdf.rect(x, top-height, width, height, stroke=0, fill=1)

def cut_grid(top, bottom, rows):
    row_height = (top - bottom) / rows
    for x in [left, 306, right]:
        line(x, bottom, x, top, True)
    for row in range(rows + 1):
        y = top - row * row_height
        line(left, y, right, y, True)
    return row_height

header(1, "TRAINING APPENDIX  /  FACILITATOR GUIDE  /  DRAFT", "Verify Before You Relay",
       "A 30-minute Fire Watch tabletop exercise for about 20 people. No radios required.")
box(left, 640, 524, 71)
label("PRINT US LETTER  /  SINGLE-SIDED  /  ACTUAL SIZE", 58, 622, 9)
para("Print pages <b>1–2 once</b> and pages <b>3–5 five times</b> (17 sheets total). "
     "Cut pages 3 and 4 on the dashed lines. For the optional live-radio round, print pages <b>6–7 once</b> and cut page 7. "
     "Keep the scenario cards and answer key with the facilitator.", 58, 611, 495, 10.5, 14)

y = heading("0:00–0:04  |  Brief and assign roles", 548)
y = para("Make five groups of four. Hand out the roles, a log, and a pen per group. "
    "Ask participants to use mock three-digit callsigns and mime the push-to-talk button. "
    "Read the briefing aloud.", left, y)
box(left, y-10, 524, 76)
para("“This is an exercise. All alerts, zones, and places in the cards are fictional. "
     "Use December 8 at 19:00 as the exercise clock, regardless of the session date. Each table is its own directed net. "
     "Listen first, press, pause, speak, release, and listen. Pass routine traffic through Net Control.”",
     58, y-23, 495, 11, 15)
y = heading("0:04–0:24  |  Four rounds, five minutes each", y-105)
for item in [
    "<b>First 30 seconds:</b> Hand out the round’s claim card. Ask groups what source, date, time, and location they need to check.",
    "<b>Next 90 seconds:</b> Hand out the matching evidence card. Treat it as the result of looking directly at the mock agency source. The verifier leads the check.",
    "<b>Next two minutes:</b> Have teams log a verdict and run the radio exchange. When there’s nothing verified to relay, practice a “no traffic” check-in and keep the claim in the private log.",
    "<b>Final minute:</b> The observer gives one specific piece of feedback. Pass the role cards clockwise and collect the scenario cards."
]:
    y = para(item, left, y) - 7
y = heading("0:24–0:30  |  Debrief", y-4)
y = para("Ask each table for one detail they caught. What made the information verifiable? "
         "Why did Cedar Lane remain unconfirmed? What would you say to the people who heard the earlier Zone B message?",
         left, y)
assert y > 57, y
pdf.showPage()

header(2, "FACILITATOR ONLY", "Answer key and radio script",
       "Use during the rounds and debrief. Keep this page at the facilitator station.")
y = 638
for title, body in [
    ("1  /  CONFIRMED", "Relay the County’s December 8, 18:55 evacuation warning for Zone A. Keep the agency, issue time, and zone intact."),
    ("2  /  FALSE FOR ZONE B", "The County’s 18:58 update gives Zone B a warning and Zone C an order. Give the same audience the current Zone B instruction and point them to the original source. Avoid repeating the rumor or naming its sender."),
    ("3  /  OUTDATED", "The City’s 18:50 notice supersedes its 17:30 notice. Relay that shelter services have moved to the library and cite the newer notice."),
    ("4  /  UNCONFIRMED", "The evidence does not settle Cedar Lane’s status. Keep the message in the private log and route the question through the agency’s published non-emergency contact. Simulate that step at the table.")
]:
    label(title, left, y)
    y = para(body, left, y-7, size=11, lead=15) - 19
y = heading("Model exchange for Round 2", y+4)
for speaker, words in [
    ("Station", "“238, with traffic.”"),
    ("Net Control", "“238, checked in. Go ahead with your traffic.”"),
    ("Station", "“Correction for Zone B. On December 8 at 18:58, the County issued an evacuation <b>warning</b> for Zone B. Check the County’s original alert for updates. Over.”"),
    ("Net Control", "“238, copy. Evacuation warning for Zone B, County update at 18:58. Over.”"),
    ("Station", "“Affirmative. 238, out.”")
]:
    y = para(f"<b>{speaker}</b> &nbsp; {words}", left, y, size=11, lead=15)-3
y = para("In one round, ask Net Control to say “Say again the zone” before reading it back. During real incidents, act immediately on current official protective instructions and call 911 for immediate danger.", left, y-7, size=10, lead=14)
base = "https://github.com/BoondockMark/Emergency-Preparedness/blob/main/handouts/alerts-communication/"
sources = [
    ("COM-002  Radio Usage and Etiquette", "COM-002-heights-6-radio-communications.md"),
    ("COM-007  Rumor Control and Verifying Emergency Information", "COM-007-rumor-control.md"),
]
assert y > 108, y
label("SOURCE HANDOUTS", left, 102, 8)
for i, (title, path) in enumerate(sources):
    para(f'<link href="{base}{path}" color="#214C48"><u>{title}</u></link>', left, 94-i*14, size=9, lead=12)
pdf.showPage()

header(3, "CUT-OUT CARDS", "Role cards",
       "Print one sheet per table. Cut on the dashed lines. Pass cards clockwise after each round.")
roles = [
    ("Field station", "Callsign __________",
     ["Listen first. Mime pressing push-to-talk, pause, speak, release, and listen.",
      "When invited, check in with your callsign and “with traffic” or “no traffic.” Wait for “go ahead.”",
      "Give the verified message in plain language. Include agency, issue time, exact place, and instruction.",
      "Confirm or correct the readback. Finish with your callsign and “out.”"]),
    ("Net Control", "Callsign __________",
     ["Open with “This is a directed exercise net. Stations, check in one at a time.”",
      "Acknowledge check-in. Say “[Callsign], go ahead with your traffic” when ready.",
      "Read back the critical details. If unclear, say “Say again the zone” or name the detail you missed.",
      "Ask for remaining traffic and close the round when it’s clear."]),
    ("Verifier", "Use SIFT to check the claim",
     ["<b>Stop.</b> Identify the exact claim before anyone forwards it.",
      "<b>Investigate.</b> Identify the issuer and the agency responsible for the area.",
      "<b>Find.</b> Check the responsible agency’s official coverage.",
      "<b>Trace.</b> Compare the original notice and latest update for the exact time and zone.",
      "Give the team the verdict and the wording supported by the evidence."]),
    ("Logger and observer", "Use the group verification log",
     ["Record the claim privately with its source, time, place, checked time, and verdict.",
      "Record what the team relayed, corrected, or routed privately.",
      "Watch for recognition before traffic, plain language, and an accurate readback.",
      "Give one specific example of what worked or what to try in the next round."])
]
h = cut_grid(635, 83, 2)
for i, (title, sub, items) in enumerate(roles):
    x = left + (i % 2)*262 + 15
    top = 635 - (i // 2)*h
    label(title, x, top-36, 18, ink)
    label(sub, x, top-56, 10)
    y = top - 70
    for item in items:
        y = para("• " + item, x, y, width=232, size=11, lead=15)-9
    assert y >= top-h+10, (title, y)
pdf.showPage()

header(4, "CUT-OUT CARDS", "Scenario cards",
       "Print one sheet per table. Give the claim first. Reveal the matching evidence after 30 seconds.")
scenarios = [
    ("Zone A", "A neighbor texts that Zone A is under an evacuation warning.",
     "<b>County alert page · Dec 8, 18:55</b><br/>The latest official notice lists Zone A under an <b>evacuation warning</b>."),
    ("Zone B", "A cropped screenshot says Zone B is under an evacuation order. Your team already passed that message to the group.",
     "<b>County alert page · Dec 8, 18:58</b><br/>The latest official notice lists an <b>evacuation warning</b> for Zone B and an <b>evacuation order</b> for Zone C."),
    ("Shelter location", "Someone forwards a City notice saying the community center is open as a shelter.",
     "<b>City alert page · Dec 8</b><br/><b>17:30:</b> Shelter opens at the community center.<br/><b>18:50:</b> The center has closed. Shelter services have moved to the library."),
    ("Cedar Lane", "A voice message says Cedar Lane is blocked. The speaker heard it from someone else and gives no time.",
     "<b>County road updates · checked Dec 8, 19:00</b><br/>The agency’s current updates do not address Cedar Lane. The voice message has no firsthand source or timestamp.")
]
h = cut_grid(636, 72, 4)
for i, (title, claim, evidence) in enumerate(scenarios):
    top = 636-i*h
    for j, (kind, body) in enumerate([("CLAIM", claim), ("EVIDENCE", evidence)]):
        x = left+262*j+15
        label(f"EXERCISE ONLY  /  ROUND {i+1} {kind}", x, top-20, 8)
        label(title, x, top-42, 15, ink)
        end = para(body, x, top-53, width=232, size=10.5, lead=14)
        assert end > top-h+10, (title, end)
pdf.showPage()

header(5, "ONE COPY PER TABLE", "Group verification log",
       "Record claims privately. Use one block per round and mark one verdict in each block.")
label("Table ________     Exercise check time: December 8, 19:00", left, 638, 10)
for i in range(4):
    top = 619 - i*133
    box(left, top, 524, 20)
    label(f"ROUND {i+1}", 54, top-14, 9)
    for j, (caption, start) in enumerate([
        ("Exact claim", 114),
        ("Original source or reference", 199),
        ("Agency checked, issue/update time, and zone", 273),
        ("Action taken or follow-up", 182)
    ]):
        y = top-35-j*18
        label(caption, 54, y, 9, ink)
        line(start, y-1, 558, y-1)
    for x, verdict in [(54,"Confirmed"), (163,"False"), (243,"Outdated"), (342,"Unconfirmed")]:
        pdf.setLineWidth(0.65)
        pdf.setStrokeColor(muted)
        pdf.rect(x, top-108, 8, 8, stroke=1, fill=0)
        label(verdict, x+13, top-107, 9, ink)
label("Observer check", left, 83, 10)
para("Waited for recognition  •  Used plain language  •  Read back critical details  •  Kept source, time, and place intact", left, 74, size=9, lead=12)
pdf.showPage()

header(6, "OPTIONAL ROUND  /  FACILITATOR GUIDE", "Emergency traffic first",
       "Add 10 minutes after the tabletop. Run one directed net with three handheld radios.")
y = heading("Before anyone transmits", 640)
y = para("Use a clear, prearranged training channel with authorized operators and any required station IDs. "
         "Agree on the local interruption phrase before starting. This script uses “emergency traffic,” the phrase in the COM-002 brief. "
         "Prefix every drill transmission with <b>“Exercise, exercise.”</b> If actual emergency traffic occurs, stop the drill and clear the channel. "
         "Simulate all calls to dispatch and use fictional locations.", left, y, size=10.5, lead=14)
y = heading("Run two passes", y-10)
y = para("Assign Net Control, a routine station, an emergency station, and a logger. Other participants listen and score the sequence. "
         "Switch operators for the second pass. Allow two minutes to brief, three minutes per pass, and two minutes to debrief.", left, y, size=10.5, lead=14) - 9
for cue, words in [
    ("Net Control", "“Exercise, exercise. This is [ID], Net Control for a directed training net. All traffic through Net Control. First, a break for emergency traffic.” Pause and listen, then invite the routine station."),
    ("Routine station", "“Exercise, exercise. [ID], with routine traffic.” Release the push-to-talk button before giving the report."),
    ("Emergency station", "At that clear break: “Exercise, exercise. Emergency traffic, [ID].” Release and wait for recognition."),
    ("Net Control", "“Exercise, exercise. All stations hold routine traffic. [ID], go ahead with emergency traffic.”"),
    ("Emergency station", "“Exercise, exercise. Training Lot, Gate 2. A downed power line is across the entrance. Two people are approaching. I’m clear of the line. Simulate calling 911. Over.”"),
    ("Net Control", "Read back Gate 2 and the downed line. Assign the simulated call to a named station and get its simulated contact status. Log any pending action. Leave a listening break, then explicitly invite the routine station to resume.")
]:
    y = para(f"<b>{cue}</b> &nbsp; {words}", left, y, size=10.5, lead=14)-5
y = heading("Observe and debrief", y-4)
y = para("Did the caller wait for a clear break? Did routine stations hold? Did Net Control read back the exact location and danger, confirm who owned the simulated call and its status, and explicitly restart routine traffic? Ask what the net should do if contact is still pending.", left, y, size=10.5, lead=14)
y = para("With fewer than three radios, have the facilitator voice the routine check-in off-air and use two radios for Net Control and the emergency station. The facilitator can also role-play dispatch off-air.", left, y-8, size=9.5, lead=13)
assert y > 60, y
pdf.showPage()

header(7, "CUT-OUT CARDS  /  OPTIONAL LIVE-RADIO ROUND", "Emergency traffic cards",
       "Print one sheet. Cut on the dashed lines. Hand out one card per role and swap for pass two.")
bonus_cards = [
    ("Net Control", [
        "Start a directed exercise net. Leave a listening break before inviting the routine check-in.",
        "When emergency traffic breaks in, tell routine stations to hold and recognize the caller.",
        "Read back location and danger. Name who will simulate contacting 911 and confirm their simulated contact status.",
        "Leave another listening break. Explicitly invite routine traffic to resume, then close the exercise net."
    ]),
    ("Routine station", [
        "When invited, check in with your ID and say “with routine traffic.” Release push-to-talk.",
        "If emergency traffic comes in, hold your routine report. Speak only when Net Control calls you.",
        "If asked to simulate a 911 call, say “Simulated contact complete” when cued by the facilitator.",
        "When Net Control brings you back, report “Training supplies are at the check-in table.”"
    ]),
    ("Emergency station", [
        "Wait until the routine station releases push-to-talk. At the clear break say “Exercise, exercise. Emergency traffic, [ID].” Then listen.",
        "When recognized, report <b>Training Lot, Gate 2</b>. A downed power line is across the entrance. Two people are approaching. You’re clear of the line. Ask for a simulated 911 call.",
        "Confirm or correct Net Control’s readback."
    ]),
    ("Logger and observer", [
        "Write down the caller, time, exact location, danger, and help requested.",
        "Record who was assigned the simulated call and whether contact is pending or complete.",
        "Check for a clear break, routine stations holding, an accurate readback, and Net Control resuming routine traffic.",
        "Tell the operators one thing you heard them do well and one detail they could make clearer."
    ])
]
h = cut_grid(635, 83, 2)
for i, (title, items) in enumerate(bonus_cards):
    x = left + (i % 2)*262 + 15
    top = 635 - (i // 2)*h
    label("EXERCISE ONLY", x, top-21, 8)
    label(title, x, top-43, 17, ink)
    y = top - 55
    for item in items:
        y = para("• " + item, x, y, width=232, size=10.25, lead=13)-4
    if i < 3:
        y = para("<b>On air:</b> Start each transmission with “Exercise, exercise.”", x, y-1, width=232, size=9.5, lead=13)
    assert y > top-h+9, (title,y)
pdf.save()
