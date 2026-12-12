#!/usr/bin/env python3
"""Builds Human-Animal-Counter-Booklet.pdf  (python3 build_booklet.py; needs reportlab)."""
import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (BaseDocTemplate, Frame, Image, KeepTogether, PageBreak, PageTemplate,
                                Paragraph, Preformatted, Spacer, Table, TableStyle)
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Circle, Polygon

HERE = os.path.dirname(os.path.abspath(__file__))
# PRINT=1 python3 build_booklet.py  ->  Human-Animal-Counter-Booklet-print-greyscale.pdf (black, greys and white only)
PRINT = os.environ.get("PRINT") == "1"
OUT = os.path.join(HERE, "Human-Animal-Counter-Booklet-print-greyscale.pdf" if PRINT else "Human-Animal-Counter-Booklet.pdf")
if PRINT:   # sonar = near-black, PIR = mid grey, plus different dash patterns, so nothing relies on colour
    INK, BLUE, ORANGE, RED, GREY = (colors.HexColor(h) for h in ("#000000", "#111111", "#5a5a5a", "#000000", "#444444"))
    PALE, NOTEBG, GRID, TRAIL = (colors.HexColor(h) for h in ("#ececec", "#f6f6f6", "#8a8a8a", "#c4c4c4"))
else:
    INK, BLUE, ORANGE, RED, GREY = colors.HexColor("#1b2a3a"), colors.HexColor("#1f77b4"), colors.HexColor("#e07b00"), colors.HexColor("#c62828"), colors.HexColor("#6b7785")
    PALE, NOTEBG, GRID, TRAIL = (colors.HexColor(h) for h in ("#eef3f8", "#fff6e5", "#c8d1db", "#b08d57"))
DASH_SONAR, DASH_PIR = ([1, 2], [6, 3]) if PRINT else ([2, 2], [2, 2])

ss = getSampleStyleSheet()
B = ParagraphStyle("B", parent=ss["Normal"], fontName="Helvetica", fontSize=10, leading=14, textColor=INK, spaceAfter=6)
H1 = ParagraphStyle("H1", parent=B, fontName="Helvetica-Bold", fontSize=20, leading=24, spaceBefore=4, spaceAfter=10, textColor=BLUE)
H2 = ParagraphStyle("H2", parent=B, fontName="Helvetica-Bold", fontSize=12.5, leading=16, spaceBefore=10, spaceAfter=4)
SM = ParagraphStyle("SM", parent=B, fontSize=8.5, leading=11.5, textColor=GREY)
CELL = ParagraphStyle("CELL", parent=B, fontSize=9, leading=12, spaceAfter=0)
CELLB = ParagraphStyle("CELLB", parent=CELL, fontName="Helvetica-Bold")
CODE = ParagraphStyle("CODE", parent=B, fontName="Courier", fontSize=8.6, leading=11.5, backColor=PALE, borderPadding=(5, 6, 5, 6),
                      spaceBefore=4, spaceAfter=10, leftIndent=4)
BUL = ParagraphStyle("BUL", parent=B, leftIndent=14, bulletIndent=2, spaceAfter=3)


def P(t, s=B): return Paragraph(t, s)
def bullets(items): return [Paragraph(i, BUL, bulletText="•") for i in items]
def code(t): return Preformatted(t.strip("\n"), CODE)
def table(rows, widths, head=True):
    data = [[Paragraph(str(c), CELLB if (head and r == 0) else CELL) for c in row] for r, row in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
    st = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("GRID", (0, 0), (-1, -1), 0.4, GRID),
          ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]
    if head: st.append(("BACKGROUND", (0, 0), (-1, 0), PALE))
    t.setStyle(TableStyle(st))
    return [t, Spacer(1, 8)]
def note(text, color=ORANGE):
    t = Table([[Paragraph(text, CELL)]], colWidths=[6.6 * inch])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), NOTEBG), ("LINEBEFORE", (0, 0), (0, -1), 3, color),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return [t, Spacer(1, 8)]


def trail_drawing():
    d = Drawing(6.6 * inch, 2.0 * inch)
    W = 6.6 * inch
    d.add(Line(10, 70, W - 10, 70, strokeColor=TRAIL, strokeWidth=10))
    d.add(String(W / 2 - 18, 52, "the trail", fontName="Helvetica-Oblique", fontSize=8, fillColor=GREY))
    def node(x, y, label, color):
        d.add(Rect(x - 26, y, 52, 24, fillColor=color, strokeColor=None, rx=4, ry=4))
        d.add(String(x, y + 8, label, textAnchor="middle", fontName="Helvetica-Bold", fontSize=8.5, fillColor=colors.white))
    node(110, 112, "sonar 1", BLUE); node(215, 112, "sonar 2", BLUE)
    d.add(Line(110, 110, 110, 78, strokeColor=BLUE, strokeDashArray=DASH_SONAR)); d.add(Line(215, 110, 215, 78, strokeColor=BLUE, strokeDashArray=DASH_SONAR))
    d.add(Line(112, 150, 213, 150, strokeColor=INK)); d.add(String(163, 154, "3 m (tape-measured)", textAnchor="middle", fontSize=8, fillColor=INK))
    node(150, 22, "PIR node", ORANGE); node(430, 22, "PIR node", ORANGE)
    d.add(Line(150, 46, 150, 62, strokeColor=ORANGE, strokeDashArray=DASH_PIR)); d.add(Line(430, 46, 430, 62, strokeColor=ORANGE, strokeDashArray=DASH_PIR))
    d.add(Rect(330, 112, 70, 24, fillColor=INK, strokeColor=None, rx=4, ry=4))
    d.add(String(365, 120, "main (USB)", textAnchor="middle", fontName="Helvetica-Bold", fontSize=8.5, fillColor=colors.white))
    d.add(String(365, 100, "your laptop", textAnchor="middle", fontSize=7.5, fillColor=GREY))
    d.add(String(232, 84, "person ->", fontSize=8, fillColor=INK))
    d.add(String(215, 34, "sonar: chest height, sees people only", fontSize=8, fillColor=BLUE))
    d.add(String(215, 20, "PIR: sees people AND animals", fontSize=8, fillColor=ORANGE))
    return d


def page(c, doc):
    c.saveState(); c.setFont("Helvetica", 8); c.setFillColor(GREY)
    c.drawString(0.9 * inch, 0.5 * inch, "Human / Animal Trail Counter: build, deploy, analyse")
    c.drawRightString(letter[0] - 0.9 * inch, 0.5 * inch, "Page %d" % doc.page)
    c.restoreState()


def build():
    doc = BaseDocTemplate(OUT, pagesize=letter, leftMargin=0.95 * inch, rightMargin=0.95 * inch, topMargin=0.8 * inch, bottomMargin=0.85 * inch,
                          title="Human / Animal Trail Counter: the complete booklet", author="PythonProLT")
    doc.addPageTemplates([PageTemplate(id="p", frames=[Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")], onPage=page)])
    S = []
    # ---------------- cover
    S += [Spacer(1, 1.4 * inch), P("Human / Animal<br/>Trail Counter", ParagraphStyle("T", parent=H1, fontSize=34, leading=40)),
          P("The complete booklet: build it, deploy it, analyse the data", ParagraphStyle("ST", parent=B, fontSize=15, leading=20, textColor=GREY)),
          Spacer(1, 0.3 * inch), trail_drawing(), Spacer(1, 0.3 * inch),
          P("Count how many people and how many animals use a trail with a handful of battery-powered micro:bit V2 boards, "
            "two ultrasonic sonars and some motion sensors. This booklet walks the whole process from an empty desk to a table of counts, "
            "and goes with the GitHub repository that holds the programs, the counting instructions, the box model and the sample data."),
          P("Companion to the <i>Hallway Sensor Mesh: Deployment Manual</i> (included in the repository). The manual covers the sensors and the network; "
            "this booklet adds the idea, the parts, the analysis and how to read the answer.", SM), PageBreak()]
    # ---------------- 1 idea
    S += [P("1. The idea", H1),
          P("When people use a trail, do the animals around it change what they do? To find out, you first need to know <b>how many people</b> "
            "and <b>how many animals</b> passed, hour by hour. Cameras can do it but somebody has to look at the pictures. This project uses cheap "
            "sensors and a little arithmetic instead."),
          P("Two kinds of sensor", H2)]
    S += table([["Sensor", "How it is mounted", "What it sees"],
                ["Two sonars (ultrasonic range finders), 2-4 m apart", "Chest height (about 1.2 m / 4 ft), same side of the trail, aimed straight across and parallel", "People. Small animals walk under the beam"],
                ["PIR motion sensors (AM312)", "Clear view of the trail, front free of leaves", "Anything warm that moves: people and animals"]],
               [1.9 * inch, 2.5 * inch, 2.2 * inch])
    S += [P("Two sonars", H2),
          P("A person walking past trips one sonar and then the other. The order is the direction and spacing / delay is the speed (3 m and a 2.1 s delay is about 1.4 m/s). "
            "The Google Sheets counting method in chapter 7 does not compute direction or speed; the second sonar is a cross-check, because a sonar can miss a person but cannot invent one."),
          P("Animals are what is left over", H2),
          P("Both people and animals trip the PIRs, and only people trip the sonars. Count the 10-second blocks in which each sensor triggered: "
            "<b>animals = PIR blocks - sonar blocks</b>. It is a rough, relative figure: one person can fill one or two PIR blocks as they walk through, so it tends to overstate animals."),
          P("The network", H2),
          P("Every micro:bit has a name (node1, node2 ...) and they relay each other's radio messages, so you can reach nodes further than one radio can. "
            "A <b>main</b> micro:bit stays plugged into your computer and sends commands. Each sensor node writes what it sees into its <b>own flash memory</b>, "
            "so the data survives a dead battery and you collect it by USB afterwards. A <b>SYNC</b> command makes every node write down its millisecond counter at the "
            "same instant, which lets the analysis put all nodes on one timeline."),
          PageBreak()]
    # ---------------- 2 parts
    S += [P("2. Parts and wiring", H1)]
    S += table([["Qty", "Part", "Notes"],
                ["5", "micro:bit V2", "1 main + 4 sensors. V2 only: a V1 has no flash log and cannot be a sensor"],
                ["2", "Sonar:bit ultrasonic sensor", "Power jumper on <b>3V3</b>. On 5V it returns zeros on battery. Reads about 3-4 m"],
                ["2", "AM312 PIR motion sensor", "3 pins; check the order on your board. 30 s warm-up"],
                ["4", "Breakout board with battery + switch", "The prototype used Wukong boards with LiPo packs"],
                ["1", "USB <b>data</b> cable", "Not a power-only cable"],
                ["1+", "3D-printed box (hardware/enclosure/Box Thingy Final.stl)", "About 85 x 185 x 100 mm if the file is in millimetres: check in your slicer"],
                ["-", "Jumper wires, masking tape, dull black or brown bags, tape measure", "Bags: open end down, holes for sonar faces and PIR domes"]],
               [0.5 * inch, 2.3 * inch, 3.8 * inch])
    S += [P("Pins that work", H2),
          P("Use pins 0, 1, 2, 8, 12, 13, 14, 15 or 16. The extension never scans the LED pins (3, 4, 6, 7, 9, 10), the buttons (5, 11) or I2C (19, 20). "
            "On a Wukong board pin 0 also drives the buzzer. The tests used <b>sonar on P14</b> and <b>PIR on P15</b>."),
          P("Each node in the example", H2)]
    S += table([["Name", "Carries", "Pin"], ["node1", "Sonar (trail position 0 m)", "P14"], ["node2", "Sonar (spacing m further)", "P14"],
                ["node3", "PIR beside the sonars (the node that sends the automatic SYNC)", "P15"], ["node4", "PIR further down the trail", "P15"],
                ["main", "Nothing: stays on your computer", "-"]], [1.0 * inch, 4.6 * inch, 1.0 * inch])
    S += note("Switch every board <b>on before you bag it</b>: the switch is out of reach afterwards.")
    # ---------------- 3 software
    S += [P("3. Software setup", H1),
          P("You need Chrome or Edge, a serial terminal at 115200 baud (recommended: <font face='Courier'>github.com/PythonProLT/serial-terminal-mesh-logger</font>, which hides the mesh hop tags and shows a live table per node; or a Chrome serial-terminal website, PuTTY or Tera Term on Windows, or <font face='Courier'>screen</font> on a Mac) "
            "and a Google account for the counting sheet."),
          P("Add the extension to MakeCode", H2)]
    S += bullets(["Open makecode.microbit.org, choose <b>New Project</b>, click <b>Extensions</b>.",
                  "Paste <font face='Courier'>https://github.com/PythonProLT/microbitRadioMesh</font> and press Enter. The extension is not part of the project repository; it lives at that address.",
                  "Its <font face='Courier'>pxt.json</font> must be a valid, non-empty file listing radio, datalogger, flashstorage and sonarbit. MakeCode only sees what is on GitHub.",
                  "If MakeCode cannot find flashstorage or sonarbit, add <font face='Courier'>github.com/bsiever/microbit-pxt-flashstorage</font> and <font face='Courier'>github.com/elecfreaks/pxt-sonarbit</font> by hand."])
    S += [P("Flash the two programs", H2)]
    S += table([["File (firmware/programs/)", "Goes on"], ["main.py", "the main micro:bit only"], ["sensor.py", "every sensor micro:bit (same program on all)"]], [2.6 * inch, 4.0 * inch])
    S += bullets(["Switch MakeCode to <b>Python</b>, delete everything, paste the file, <b>Download</b> and copy the .hex onto the MICROBIT drive.",
                  "On <b>one motion-sensor node only</b>, remove the <font face='Courier'>#</font> in front of <font face='Courier'>sensornode.sync_every(10)</font> before flashing. It then sends SYNC every 10 minutes. Never use a sonar node for this.",
                  "Flashing erases the data log, so never reflash a node that holds data you want."])
    S += [P("Name every node (once, over USB)", H2),
          code("SET name node1        ->  OK name=node1\nCFG                    ->  shows name, quiet time, channels\nSTATUS                 ->  v=0.10.x  up=...  t=...  clk=..."),
          P("Unplug it and label it. The name becomes the CSV file name later, so use short lowercase names. The main micro:bit is already named <b>main</b>."), PageBreak()]
    # ---------------- 4 configure
    S += [P("4. Configure the network", H1),
          P("All commands are typed on the <b>main</b> console. Put <font face='Courier'>@node1</font> in front to address one node, <font face='Courier'>@*</font> for all."),
          P("Step 1: time and date", H2),
          code("DATE 11 27 2026       (month day year)\nTIME 13 05 00         (24-hour; press Enter on that second of your phone's clock)\n@node1 STATUS         (clk= should show the time you set)"),
          P("A node's clock lives in RAM and is lost when it loses power. Set it after the last power-on, in the field, and again if a node restarts."),
          P("Step 2: sensors and quiet time", H2),
          code("@node1 PAIR sonar      (hold something 20 cm - 4 m in front; pair the sonar first)\n@node3 PAIR pir        (wave in front within 8 s)\n@node1 SET ch1 sonar 14 3500     (by hand: kind, pin, trigger distance in mm)\n@node1 SET quiet 4     (sonar nodes: 4 s between logged triggers)\n@node3 SET quiet 2     (PIR nodes: 2 s)\n@node1 READ 1          (sonar: mm;  PIR: 0 at rest, 1 on movement)"),
          P("Set the sonar's distance a little past the far edge of the trail but shorter than the nearest bush or trunk behind it. A person is in the beam 2-3 s, so a quiet time of 1 would log several rows per pass."),
          P("Step 3: SYNC", H2),
          code("SYNC       ->  every node answers  SYNCED <number> hops=<n>"),
          P("SYNC lines up the nodes' millisecond counters. Time and date alone are good to about 1 s and two micro:bits drift apart by 20-40 ppm (0.5-0.7 s over 5 h). "
            "Run SYNC at the start, let one node repeat it every 10 minutes, and run it once more before you power down."),
          PageBreak()]
    # ---------------- 5 bench + deploy
    S += [P("5. Bench test, then deploy", H1), P("Bench test every node at your desk, with sensors and batteries in. You cannot easily fix a node once it is bagged and mounted.")]
    S += table([["Check", "Command", "Healthy answer"],
                ["Reach", "@node1 PING", "PONG hops=1 via ... (2+ = relayed)"],
                ["Identify", "@node1 BEEP", "3 beeps, heart, scrolls its name"],
                ["Version / clock", "@node1 STATUS", "v=0.10.x, clk= correct"],
                ["Sensor", "@node1 READ 1", "sonar mm changes with a hand; PIR 0 then 1"],
                ["Logging", "trigger it, check the log", "rows with name, channel, kind"],
                ["Sync", "SYNC", "SYNCED from every node"]], [1.2 * inch, 2.0 * inch, 3.4 * inch])
    S += [P("On site", H2),
          P("Mount the nodes first, <b>power them on, then set the time</b> (power-on is what resets each clock)."), ]
    S += bullets(["<b>Sonars</b>: chest height (1.2 m), same side, aimed straight across and parallel, 2-4 m apart. <b>Measure the spacing with a tape</b>: it is the one distance the analysis needs. Check the far edge of the trail with a person standing there and READ.",
                  "<b>PIRs</b>: clear view of the trail, front free of leaves. Note each PIR's distance along the trail from sonar 1.",
                  "<b>Radio</b>: tens of metres in the open, less through trees. Check each node from where the main micro:bit will sit.",
                  "<b>Bags</b>: open end down, sensor faces clear, dull colours."])
    S += [P("On-site order", H2)]
    S += bullets(["Switch on every node; wait 30 s for the PIRs to warm up.", "<font face='Courier'>@* PING</font>; fix any node that does not answer.",
                  "<font face='Courier'>DATE</font>, then <font face='Courier'>TIME</font>; check one node with STATUS.", "<font face='Courier'>SYNC</font>; confirm every node answers.",
                  "BEEP each node to confirm which board is which; READ each sensor.", "<b>Write down</b> the spacing, PIR positions and where each node is.",
                  "Do the calibration walks (below), then leave."])
    S += note("<b>Calibration walks (15 minutes, worth it).</b> Walk past the sonars a known number of times: both directions, at a walk and a jog, a few with a partner. "
              "Write down the count and the clock time of the first walk. Afterwards, count just that time window in the sheet (chapter 7): the people count should be close to the number of walks, "
              "and motion minus people should be near zero.")
    S += [P("Battery: a sonar node on a LiPo lasts roughly 25 h, a motion-only node 35 h or more; cold nights cut that by 10-30 %. These are estimates; bench-test one node if the end of the recording matters.", SM),
          PageBreak()]
    # ---------------- 6 collect
    S += [P("6. Collect the data", H1),
          P("If the nodes are still running, plug the main micro:bit into your computer and type <font face='Courier'>SYNC</font> once more; confirm every node answers."),
          P("Export one CSV per node", H2)]
    S += bullets(["Bring each node home <b>with its battery still connected</b> and plug it in with a data cable. <b>Do not flash anything onto it</b>: a new program erases the log.",
                  "Open <b>MY_DATA.HTM</b> on the MICROBIT drive in a browser; use its download button to save a CSV.",
                  "<b>Rename each file to the node's name</b> (node1.csv ...) and put them all in one folder."])
    S += [P("What a file looks like", H2),
          code("timestamp,channel,kind,pin,value,ms\n2026-11-27 16:02:11,1,sonar,14,1240,3847221     sonar saw something 1240 mm away\n2026-11-27 16:02:13,1,sonar,14,1105,3849350     the other sonar saw it 2.1 s later\n2026-11-27 16:02:12,1,pir,15,1,3848010          a PIR fired\n2026-11-27 16:10:03,0,sync,1,4412,4351006       SYNC row: value = number, pin = hops"),
          P("Check the files before counting", H2),
          P("Chapter 7 lists five quick checks to run in the sheet: clock set, last row near pickup, SYNC rows present, no restarts, no stuck sonar. "
            "A node whose clock was never set (year 2000) can still be counted for a whole recording, but not for a time of day.")]
    S += note("The first trail test files in the repository (data/mt-thom-2026-11) show exactly these problems: clocks never set, no SYNC rows, and one node that restarted six times. "
              "They are kept as examples of real data, not as results.")
    S += [PageBreak()]
    # ---------------- 7 count
    S += [P("7. Count in a Google Sheet", H1),
          P("The counting is one formula pattern. Make a Google Sheet, then <b>File &gt; Import &gt; Upload</b> each node's CSV with <i>Insert new sheet(s)</i>, and "
            "<b>rename each tab to the node's name</b> (node1, node2, node3, node4). Every tab has the columns "
            "A Time (seconds), B timestamp, C channel, D kind, E pin, F value, G ms."),
          P("The formula", H2),
          P("People, from a sonar tab:"),
          code('=IFERROR(ROWS(UNIQUE(FILTER(INT($A$2:$A/10), $D$2:$D="sonar"))),0)'),
          P("Motion-sensor triggers, from a PIR tab: the same formula with \"pir\":"),
          code('=IFERROR(ROWS(UNIQUE(FILTER(INT($A$2:$A/10), $D$2:$D="pir"))),0)'),
          P("For another tab, put its name in front of each range, e.g. <font face='Courier'>node2!$A$2:$A</font>. "
            "<font face='Courier'>INT($A$2:$A/10)</font> numbers each row's time in 10-second blocks; <font face='Courier'>FILTER</font> keeps only the sonar (or PIR) rows; "
            "<font face='Courier'>UNIQUE</font> collapses repeats; <font face='Courier'>ROWS</font> counts what is left. The answer is the <b>number of 10-second blocks in which that "
            "sensor triggered</b>. One person passing a sonar gives several rows within a couple of seconds and counts once."),
          P("The Counts tab", H2)]
    S += table([["", "A", "B"], ["2", "People, sonar 1", "formula for node1, \"sonar\""], ["3", "People, sonar 2", "formula for node2, \"sonar\""],
                ["4", "<b>People</b>", "=MAX(B2,B3)"], ["5", "Motion triggers, PIR 1", "formula for node3, \"pir\""], ["6", "Motion triggers, PIR 2", "formula for node4, \"pir\""],
                ["7", "<b>Animals at PIR 1</b>", "=B5-B4"], ["8", "<b>Animals at PIR 2</b>", "=B6-B4"]], [0.5 * inch, 2.6 * inch, 3.5 * inch])
    S += [P("Both people and animals trip the PIRs, and only people trip the sonars, so <b>motion triggers minus people leaves the animals</b>. The larger sonar count is used as the "
            "people count (a sonar can miss someone, it cannot invent one). Do not add the two PIR rows together: both see the same people."),
          P("Only part of the day", H2),
          P("Put a start and an end time in Counts!B10 and Counts!B11 and add two conditions to the FILTER, on every tab:"),
          code('=IFERROR(ROWS(UNIQUE(FILTER(INT(node1!$A$2:$A/10), node1!$D$2:$D="sonar",\n   node1!$B$2:$B>=Counts!$B$10, node1!$B$2:$B<=Counts!$B$11))),0)'),
          P("This needs each node's clock to have been set: column B must show 2026 dates, not year 2000."),
          P("Check each tab before you trust it", H2)]
    S += table([["Check", "Formula", "Healthy"],
                ["Clock was set", "=MIN(node1!$B$2:$B)", "a 2026 date, not year 2000"],
                ["Last row", "=MAX(node1!$B$2:$B)", "near your pickup time (much earlier = battery died)"],
                ["SYNC rows", "=COUNTIF(node1!$D$2:$D,\"sync\")", "1 or more"],
                ["Restarts", "H3: =IF(G3&lt;G2,1,0), fill down, then =SUM(H:H)", "0 (ms only counts up)"],
                ["Stuck sonar", "rows of UNIQUE(FILTER(F, D=\"sonar\"))", "more than 1 distinct value"]], [1.2 * inch, 3.2 * inch, 2.2 * inch])
    S += [P("Try it on the demo data", H2),
          P("<font face='Courier'>data/demo/</font> has four simulated CSVs from a two-hour deployment with <b>70 people</b> and <b>30 animal visits</b> (13 at node3, 17 at node4). "
            "Import them and your sheet should show:")]
    S += table([["Cell", "Value"], ["People, sonar 1 (node1)", "67"], ["People, sonar 2 (node2)", "69"], ["Motion triggers, node3 / node4", "103 / 107"],
                ["Animals at PIR 1 / PIR 2", "34 / 38"]], [3.6 * inch, 3.0 * inch])
    S += [P("The people count lands within 1 of the true 70. The animal figures are about double the true 13 and 17: one person can fill one or two PIR blocks as they walk through, "
            "so this method overstates animals. Treat the animal number as a rough, relative figure."),
          PageBreak()]
    # ---------------- 8 interpreting
    S += [P("8. Trusting the numbers", H1), P("What this method can and cannot say:")]
    S += table([["Limit", "What happens", "What to do"],
                ["Groups", "Two people side by side, or within the same 10 seconds, count once", "Fine for counts over hours, poor for individuals"],
                ["Dogs and children", "A dog at heel does not break the beam; its PIR rows usually fall in the owner's 10-second block", "Mention it when you report"],
                ["Animals vs people", "An animal passing in the same 10 seconds as a person is not separated; one person filling two PIR blocks overstates animals", "Treat the figure as relative; compare places and hours counted the same way"],
                ["Large animals", "A deer or bear can trip a sonar and look like a person", "Placement and trigger distance; calibration walks show how much it matters"],
                ["Species", "None: the PIR only says 'warm and moving, not a person'", "Add a camera if you need species"],
                ["Weather, sun, wind", "Sun and moving leaves can trip a PIR", "Aim the PIR away from vegetation; keep its dome clear"],
                ["Absolute counts", "Counts are relative to the setup", "Compare hours or sites measured the same way; do not quote the count as a census"]],
               [1.3 * inch, 2.9 * inch, 2.4 * inch])
    S += [P("Reporting", H2),
          P("Report people and animal figures <b>per hour</b> and their ratio, state the limits above, and use the same sensors, spacing, block length and time window when you compare two places. "
            "Background reading: Reilly, Tobler, Sonderegger and Beier (2017), <i>Spatial and temporal response of wildlife to recreational activities in the San Francisco Bay ecoregion</i>, "
            "Biological Conservation 207, 117-126.")]
    # ---------------- 9 reference
    S += [P("9. Quick reference", H1)]
    S += table([["Command", "What it does"],
                ["DATE 11 27 2026 / TIME 13 05 00", "Set date / time on main and every node"], ["SYNC", "Every node logs its ms counter and answers SYNCED"],
                ["@node1 PING", "Does it answer; hops and path"], ["@node1 STATUS", "Version, uptime, temperature, signal, clock"],
                ["@node1 BEEP [word]", "Beep 3 times, show its name"], ["@node1 READ 1", "Read channel 1 now"], ["@node1 SONAR 1", "Sonar diagnostics (3 timings)"],
                ["@node1 CFG", "Name, quiet time, channels"], ["@node1 PAIR sonar|pir|digital|mic|analog", "Find a sensor on a free pin"],
                ["@node1 SET ch1 sonar 14 3500", "Channel 1 by hand: kind, pin, trigger distance"], ["@node1 UNPAIR 1", "Switch channel 1 off"],
                ["@node1 SET quiet 4", "Seconds between logged triggers"], ["@node1 SET name node1", "Rename (best over USB)"],
                ["@node1 LOGCLEAR", "Erase that node's log now"], ["@node1 LEAVE 60 / JOIN", "Leave the mesh for 60 s (test rerouting)"], ["HELP", "List commands"]],
               [3.0 * inch, 3.6 * inch])
    S += [P("Troubleshooting", H2)]
    S += table([["Symptom", "Likely cause", "What to do"],
                ["Sonar always reads 0", "Power jumper on 5V, or weak battery", "Jumper to 3V3; fresh battery; @node SONAR 1"],
                ["PAIR pir fails or picks the wrong pin", "Still warming up, or no movement within 8 s", "Wait 30 s, pair the sonar first, or use SET"],
                ["ERR UNKNOWN", "Command not known on that node", "Check STATUS version and the program"],
                ["No answer to PING", "Out of range, wrong radio group, no sensor program", "Move closer, check the group, reflash"],
                ["Clock reads wrong time", "Node lost power after you set it", "DATE and TIME again, then SYNC"],
                ["Extension will not add", "Dependency failed, or pxt.json empty/invalid", "Add flashstorage and sonarbit by hand; check pxt.json"],
                ["ms column drops toward zero", "Node restarted", "Rows after the restart cannot be lined up by SYNC"],
                ["Far more animals than expected", "One person filling two PIR blocks, or wind or sun on the PIR", "Expect some overstatement (chapter 7); aim PIR away from leaves"]],
               [1.9 * inch, 2.4 * inch, 2.3 * inch])
    S += [P("Field checklist", H2)]
    S += bullets(["Parts: 5 micro:bits, 2 Sonar:bits (3V3 jumper), 2 PIRs, boards, charged batteries, wires, bags, tape, tape measure, USB data cable, laptop.",
                  "At the desk: extension added, programs flashed, names set, bench test passed, every board switched on, bagged.",
                  "On site: mount, power on, wait 30 s, @* PING, DATE, TIME, SYNC, BEEP each, READ each, write down spacing and positions, calibration walks.",
                  "On return: SYNC once more, battery still connected, export MY_DATA.HTM per node, rename to node names, import into Google Sheets, run the checks, read the Counts tab."])
    doc.build(S)
    print("wrote", OUT)


if __name__ == "__main__":
    build()
