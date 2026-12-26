"""All the words on the site. Edit here, then run:  python3 build.py

Photos are written as (code, description). Until photos/<code>.jpg exists,
the site shows a placeholder with that code and description.
Codes: 1 = opening page, 2 = Formula SAE, 3 = Field AI, 4 = Virtus, 5 = PEV.
"2a" is on a chapter, "2.1a" is on that chapter's first project page.
"""

NAME = "Gabriel Schoene"
EMAIL = "gabemschoene@gmail.com"
TAGLINE = ("Electrical engineer. I design circuit boards, build the hardware around them, "
           "and test it all the way to installation.")
HELLO = "Hi, I’m Gabe!"
# links point at chapters on the opening page
INTRO = ("I’m an electrical engineer who <a href=\"#virtus\">designs circuit boards</a>, builds the hardware around them "
         "and <a href=\"#field\">tests it</a> all the way to installation. Pick a project below.")

PORTRAIT = ("1a", "Gabe in a graduation gown on an electric unicycle in front of UCI’s inflatable anteater")

# ------------------------------------------------------------------ chapters
CHAPTERS = {
    "fsae": dict(
        nav="Formula SAE",
        title="Anteater Electric Racing",
        card_title="Formula SAE",
        card_sub="Anteater Electric Racing, UC Irvine",
        dates="2023 to 2026",
        card_pic=("1b", "Car 94 on the paddock with its driver seated and two team members behind"),
        hover=("I led the electrical team that took UC Irvine's first electric car to Formula SAE Michigan, "
               "and designed its safety and high-voltage boards. We passed two technical inspections, and an "
               "inspector called ours the “best Orion-based battery.”"),
        role="Chief Electrical Engineer, UC Irvine Formula SAE Electric",
        when="September 2023 to June 2026",
        intro=("I joined as a general member and finished as Chief Electrical Engineer. Along the way I rebuilt "
               "the electrical team, defined the car's electrical architecture, and designed or led most of its circuit boards."),
        pic=("2a", "The team on the campus steps with the finished car"),
    ),
    "field": dict(
        nav="Field AI",
        title="Field AI",
        card_title="Field AI",
        card_sub="Robotics payload hardware",
        dates="2025 to 2026",
        card_pic=("1c", "Gabe sitting on the lawn with a humanoid and two quadruped robots"),
        hover=("I designed, tested and repaired the electronics that ride on Field AI's robots, and supported them on site. "
               "I brought GNSS covariance from over 30 m to under 1 m on four payloads, and recovered 10+ boards worth ~$15K."),
        role="Hardware Engineering Intern",
        when="January 2025 to July 2026",
        intro=("I worked on the payloads the robots carry: designing new hardware, finding out why things failed, "
               "and keeping units moving to customers."),
        pic=("1c", "Gabe sitting on the lawn with a humanoid and two quadruped robots"),
    ),
    "virtus": dict(
        nav="Virtus",
        title="Virtus Maritime",
        card_title="Virtus Maritime",
        card_sub="Unmanned surface vessels",
        dates="2026 to present",
        card_pic=("1d", "Unmanned surface vessel on open water"),
        hover=("I design and build the electronics for unmanned surface vessels, from circuit boards and sheet-metal "
               "enclosures through installation on the vessel. I designed 15 PCB layouts in my first 8 weeks of board work."),
        role="Electrical Engineer",
        when="August 2026 to present",
        intro=("I design the vessel's power, sensing, communication and actuation electronics. The team is small, "
               "so I also do much of the fabrication, assembly and installation."),
        pic=("1d", "Unmanned surface vessel on open water"),
    ),
    "pev": dict(
        nav="PEV",
        title="Personal electric vehicles",
        card_title="PEVs",
        card_sub="Personal electric vehicles",
        dates="Personal projects",
        card_pic=("1e", "Pink electric scooter with its new battery pack mounted and charging"),
        hover=("Off the clock I build and ride small electric vehicles. "
               "That includes rebuilding a pink scooter around a battery pack I assembled from individual cells."),
        role="Personal projects",
        when="",
        intro=("Off the clock I build and ride small electric vehicles, from a scooter rebuild to the electric "
               "unicycle I rode to graduation photos."),
        pic=("5a", "The pink scooter stripped to its frame in the garage"),
    ),
}

# ------------------------------------------------------------- Formula SAE
FSAE_ALSO = [
    ("Charger board", "Simplified the charging cart's wiring enough that general members could build it. Jumpers choose whether the battery management system or the charger handles the J1772 handshake."),
    ("Driver interface board", "Specified it and mentored a mechanical engineer through their first PCB. It replaced loose buttons and LEDs that kept breaking, and had no failures all season."),
    ("PCB workflow", "Moved the team from emailed files to GitHub, with KiCad as the single parts list. Ordering errors dropped."),
]

# Ampeater Evo, generation by generation. Gen 0 is the car as found.
EVO_PACKS = [
    ("Gen 0", "2.4b", "A 51 V golf-cart battery, shown with its charger"),
    ("Gen 1", "2.4c", "Headway cylindrical cells from the first 80 V pack"),
    ("Gen 2", "2.4d", "An A123 module rated 85.8 V and 5.05 kWh"),
]
EVO_GENS = [  # name, date, nickname
    ("Gen 0", "2023", "Glorified golf cart"),
    ("Gen 1", "2023 to 2024", "Hot-rodded golf cart"),
    ("Gen 2", "fall 2024", "FSAE spec attempt"),
]
# The Evo page is one table with a column per generation. Each row is one of:
#   ("photo", title, shape, [(code, description), "a centered note" or None, per generation])
#   ("text",  title, [short value, per generation])
#   ("prose", title, [sentences or a list of bullets, per generation])
#   ("all",   title, text that applies to every generation)
EVO_TABLE = [
    ("prose", "What I contributed", [
        "Joined in September 2023. The car ran dual motors from a golf-cart battery, and nobody had documented how it was wired.",
        ["Architected changes to the shutdown circuit to integrate the new BMS.",
         "Designed, printed and installed the BMS enclosures.",
         "Traced the undocumented wiring to understand the system. Did not document it&nbsp;:("
         "<ul><li>Found that the precharge sequence was wired in the wrong order, engaging the precharge resistor last instead of first.</li></ul>",
         "Did the initial design of the latch board that holds the car off after a fault, then passed it to a teammate."],
        ["Led the electrical team of 3 members through a second overhaul.",
         "Integrated the latch board, insulation monitoring and emergency stop."],
    ]),
    ("photo", "Battery", "r43", [(code, d) for _, code, d in EVO_PACKS]),
    ("photo", "Rear of the car", "sq", [
        ("2.4g", "Dual motor controllers before the rebuilds"),
        ("2.4k", "Main scope of change was the BMS integration"),
        ("2.4h", "Enclosure hid the mess from judges"),
    ]),
    ("text", "Pack", ["Allied golf-cart battery", "3 × 25.6 V Headway modules", "A123 module"]),
    ("text", "Chemistry", ["LiFePO4", "LiFePO4", "LiFePO4"]),
    ("text", "Nominal voltage", ["51.2 V", "76.8 V", "85.8 V"]),
    ("text", "Full voltage", ["58.4 V", "87.6 V", "93.6 V"]),
    ("text", "Peak current", ["300 A", "1200 A", "1200 A"]),
    ("text", "Capacity", ["105 Ah", "48 Ah", "58.8 Ah"]),
    ("text", "Energy", ["~5 kWh",
                        '3.7 kWh <span class="aside">(one of the packs was bad and caused premature undervoltage protection)</span>',
                        "5.05 kWh"]),
    ("text", "Battery weight", ["49 kg",
                                '~50 kg <span class="aside">(pack weight alone, estimated from the Headway cells)</span>',
                                '45 kg <span class="aside">(pack weight alone)</span>']),
    ("text", "BMS", ["Integrated", "JK smart BMS", "Orion BMS 2"]),
    ("all", "Motors", 'Dual Motenergy ME1507 <span class="aside">(each 14.5 kW continuous, 44 kW peak, 134 Nm)</span>'),
    ("all", "Controllers", 'Dual Kelly KLS96601 <span class="aside">(each 24 to 96 V, 240 A continuous, 600 A peak)</span>'),
    ("photo", "High-voltage electronics", "sq", [
        "Integrated BMS sealed in pack",
        ("2.4e", "Battery management board and relay in a printed enclosure"),
        ("2.4f", "Included FSAE-required electronics; significant scope increase"),
    ]),
    ("photo", "At the track", "r32", [
        ("2.4i", "Evo at the track in October 2023"),
        "Gen 2 came before the next Shootout",
        ("2.4j", "The team with Evo at the SoCal Shootout"),
    ]),
    ("prose", "Competition", [
        "Dead last",
        "N/A",
        'Passed technical inspection at the SoCal Shootout. Finished second, the program\'s first podium. '
        '<a href="competition-debriefs.html">Read the debrief</a>',
    ]),
]
# The forms on the ESF page. The files are in files/; after changing one, run esf_view.py too.
# "tabs" are shortcuts into the web copy: (label, tab name in lower case, spaces as dashes)
ESF_FORMS = [
    dict(year="2025", title="2025: our first one", file="AER-2025-ESF.xlsx",
         points=["The program’s first ESF, and I wrote it."],
         tabs=[("Schematics", "ts-schematics"), ("Battery", "accumulator"), ("Precharge", "prechargedischarge"),
               ("Charging", "charging"), ("Shutdown", "shutdown-circuit"), ("Datasheets", "datasheets")]),
    dict(year="2026", title="2026: the judge liked it", file="AER-2026-ESF.xlsx",
         points=["The judge on our schematics: “well-executed. They are clear and show that requirements are met.”",
                 "The car we took to Michigan."],
         tabs=[("Schematics", "ts-schematics"), ("Battery", "tractive-battery"), ("Precharge", "prechargedischarge"),
               ("Charging", "charging"), ("Shutdown", "shutdown-circuit"), ("Datasheets", "datasheets")]),
]

# Schematics shown on the ESF page: (heading, [(picture name in esf/media, title, the tab it is on)])
# The first of each group is shown full width, the rest two to a row.
ESF_SCHEMATICS = [
    ("Schematics I drew in 2026", [
        ("2026-image1", "Inside the battery", "TS Schematics"),
        ("2026-image2", "High voltage outside the battery", "TS Schematics"),
        ("2026-image24", "Shutdown circuit", "Shutdown Circuit"),
        ("2026-image20", "Charging, high-voltage side", "Charging"),
        ("2026-image19", "Charging shutdown circuit", "Charging"),
    ]),
    ("Schematics I drew in 2025", [
        ("2025-image2", "Inside the battery", "TS Schematics"),
        ("2025-image1", "High voltage outside the battery", "TS Schematics"),
        ("2025-image10", "Shutdown circuit", "Shutdown Circuit"),
        ("2025-image7", "Charging, high-voltage side", "Charging"),
        ("2025-image6", "Charging shutdown circuit", "Charging"),
    ]),
]

# High-voltage board page. The labeled pictures are drawn from these by annotate_hvb.py (run it after editing).
# (title, text, arrow tips on the photo, top-left corner of the label and optionally its width).
# A tip can carry a third number: the x on the label that its arrow leaves from.
HVB_FIXES = [
    ("Fuse block and all its wiring", "Removed. One 12 V feed comes in and the board passes it on.", [(325, 335)], (24, 28)),
    ("Splice buried under tape", "Gone. CAN branches on HVB.", [(385, 822)], (24, 1150)),
    ("Relay connectors could be swapped", "One keyed connector for both coils.", [(1448, 522, 1600)], (1420, 28)),
    ("Many lugs stacked on one post*", "High-voltage devices now feed from HVB.", [(715, 892), (1050, 958)], (690, 1150)),
]
HVB_NOTE = "*No inline fuses is a rules violation"  # footer under the photo
HVB_BEFORE = ("2.2b", "Last year's high-voltage enclosure, with each problem and its fix labeled")

# The new pack, labeled the same way.
HVB_NEW_FIXES = [
    ("One board in the pack", "Precharge, ready-to-move light, fusing and CAN.", [(832, 930)], (24, 860, 620)),
    ("High voltage lands on the board", "Devices feed from HVB, so fewer lugs stack on posts.", [(925, 690)], (24, 420, 620)),
    ("Only 2 inline fuses", "Down from 7. The rest are fused on HVB.", [(1415, 290), (2028, 700)], (1750, 24, 626)),
    ("Standard plugs, no splices", "CAN, 12 V and BMS/bulkhead plug into the board.", [(1090, 1185), (1370, 1195)], (860, 1400, 760)),
]
HVB_AFTER = ("2.2f", "This year's battery, with each improvement labeled")

# Board pictures. Positions are mm from the board's top-left corner; a note is (text, center, arrow tips).
# "pad" is the room left and right of the board for labels. Both pictures use the same scale.
# "circles" are (center, half width, half height).
HVB_BOARDS = [
    dict(code="2.2c", label="Before: my teammate's precharge board", desc="The original precharge board, with its voltage sense and identical IR coil connectors circled",
         src="pics/AER/KZ:MZ/HVB/PCC old board top.png", size=(170.3, 151.7), pad=(13, 2), height_side="left",
         loops=[
             [(40.4, -0.4), (124.7, -0.4), (124.7, 19.5), (97.6, 19.5), (97.6, 35.6), (40.4, 35.6)],
         ],
         circles=[((11.0, 116.5), 11.5, 7.4), ((11.0, 132.0), 11.5, 7.4)],
         notes=[("Voltage sense", (82.5, -3.0), []),
                ("Identical IR coil\nconnectors", (52.0, 135.0), [(22.8, 118.0), (22.8, 132.0)])]),
    dict(code="2.2d", label="After: my refresh", desc="The refreshed board, with each change labeled",
         src="pics/AER/KZ:MZ/HVB/PCC new board top.png", size=(123.5, 151.7), pad=(44, 53), height_side="right",
         loops=[
             [(40.9, 0.7), (85.4, 0.7), (85.4, 12.2), (88.2, 12.2), (88.2, 55.5), (40.9, 55.5)],
             [(59.7, 84.9), (72.3, 84.9), (72.3, 103.5), (46.7, 103.5), (46.7, 120.2), (26.7, 120.2), (26.7, 109.6), (38.2, 109.6), (38.2, 92.3), (59.7, 92.3)],
         ],
         notes=[
             ('High-accuracy components & tighter layout', (97.7, -11.5), [(83.0, 0.4)]),
             ('Voltage sense', (64.6, -1.0), []),
             ('Low-bias amp', (152.0, 50.0), [(72.0, 49.5)]),
             ('TVS\nfor CAN', (-22.0, 42.7), [(9.2, 42.7)]),
             ('HV outputs on board:\nfewer lugs on posts', (154.4, 37.0), [(106.0, 37.0)]),
             ('BMS / bulkhead\ninputs swappable', (-23.0, 67.0), [(3.8, 59.5), (3.8, 75.5)]),
             ('Tabs down:\nprevents shorts', (-23.0, 83.5), [(22.8, 83.5)]),
             ('RTML', (53.2, 98.7), []),
             ('CAN / 12 V:\nidentical outputs', (-23.0, 121.0), [(3.8, 99.0), (3.8, 113.0), (3.8, 127.0), (3.8, 145.0)]),
         ]),
]
HVB_COMPARE = [  # (what, before, after)
    ("Size", "170 × 152 mm", "124 × 152 mm"),
    ("Functions", "Precharge", "Precharge, ready-to-move light, fusing, HV/LV/CAN distribution"),
    ("Sense", "Voltage", "Voltage, 2 × resistor temp, safety bus voltage, low-bias amp (TLV2372)"),
    ("Poka-yoke", "IR coils easily swapped", "IR coils can’t be swapped. 4-pin power/CAN and 6-pin input/BMS are standard, swappable ports"),
]
# The divider rework. The outlines follow "HV mods circled.png"; points are pixels in that file.
HVB_MODS = dict(
    code="2.2e", desc="Back of the board with both reworked voltage sense dividers circled",
    photo="pics/AER/KZ:MZ/HVB/MZ HVB MODS. PLS CIRCLE MODS.HEIC",
    crop=(0, 569, 2983, 3929),  # the part of the photo the template shows
    template=(-21.0, 568.7, 0.416),  # template pixel = (photo pixel - origin) * scale
    loops=[
        [(492,435),(538,445),(594,486),(643,535),(699,573),(744,625),(767,674),(765,730),(741,768),(702,780),(667,757),(639,708),(622,645),(587,601),(545,566),(489,531),(447,482),(439,451),(461,435)],
        [(297,716),(349,720),(412,751),(489,786),(535,811),(559,853),(563,922),(563,1034),(559,1125),(538,1164),(489,1178),(440,1164),(405,1122),(398,1062),(412,992),(435,936),(433,895),(391,867),(314,825),(266,779),(259,748),(273,727)],
    ],
    text="Adding the buffer turned out to be a good call. Its ultra-low input bias current made it possible to raise both sense "
         "dividers (circled) to 50 MΩ and keep the readings accurate, so we met the leakage requirement and passed re-tech the next day. "
         "<a href=\"competition-debriefs.html#michigan\">Read the competition debrief</a>.",
)

DEBRIEF_SLIDE = ("2.3d", "Team debrief slide after the 2024 SoCal Shootout, listing the problems on track and their fixes")
DEBRIEF_TEAM_PIC = ("2.4j", "The team with Evo at the SoCal Shootout")  # same photo as on the Evo page
# (issue, problem, action, result, (photo code, caption) or None)
MICHIGAN_ISSUES = [
    ("Contactors would not close",
     "Both contactors would not close.",
     "Used the low-voltage sense I had added to the high-voltage board to diagnose a contactor brownout, then raised the low-voltage bus from 12 V to 14 V to compensate.",
     "The car started the morning of competition for the first time.",
     None),
    ("Battery leakage",
     "Failed battery inspection on a new limit for leakage between the contactor poles.",
     "Reworked the voltage dividers on the high-voltage board to use more than 50 MΩ total resistance. The very low input bias current op-amp I had specified kept the readings accurate.",
     "Passed battery re-inspection the next day.",
     ("2.3c", "Reworked voltage dividers on the high-voltage board, circled")),
]
SOCAL_OUTCOME = "Passed technical inspection and finished second, the program's first podium."
MICHIGAN_OUTCOME = "Two inspection stickers in the program's first EV entry. A technical inspector called ours the “best Orion-based battery.”"
MICHIGAN_PIC = ("2.3e", "The team with the car at FSAE Michigan")

# ---------------------------------------------------------------- Field AI
FIELD_ALSO = [
    ("Deployment support", "Supported the deployment team on site with customers, and hauled equipment to test sites and demos."),
    ("Off-road test days", "Drove the chase vehicle behind an autonomous side-by-side, recovered it when needed, mounted its PTZ camera, and kept the vehicles and test trailer in working order."),
    ("Manufacturing", "Built and tuned payloads, crimped and assembled cable harnesses, and tracked parts in InvenTree so builds stayed stocked."),
    ("Bring-up", "Brought up and debugged payloads over SSH on Linux, and validated cooling with CPU burn-in tests."),
]
FIELD_ALSO_PIC = ("3c", "Installing the PTZ camera on the off-road vehicle's roll cage")

# Shore Power page. Labels are drawn by annotate_shore.py: (text, label center, arrow tip), in the render's own pixels.
SHORE_HERO = "Field/shore/01 Shore Power enclosure.png"
SHORE_BOARD = [  # code, render, heading, description, labels, lettering size
    ("3.1c", "Field/shore/03 Shore Power board.png", "From the front: what faces out of the box",
     "Render of the interface board from the front, with each outside connector labeled", [
         ("Ethernet in", (250, 430), (372, 574)),
         ("Mains inlet and switch", (1400, 95), (1420, 262)),
         ("Power LED", (2040, 190), (1992, 304)),
         ("XT30 to Unitree payloads: power only", (1540, 775), (1231, 634)),
         ("DB25 to Spot payloads: 48 V and Ethernet", (1000, 950), (850, 826)),
     ], 40),
    ("3.1d", "Field/shore/04 Shore Power board - rear.png", "From behind: what wires to the power supply",
     "Render of the interface board from the back, with the two headers that wire to the power supply labeled", [
         ("J1: switched mains to the supply", (470, 660), (466, 505)),
         ("J3: 48 V back from the supply", (1085, 850), (1270, 704)),
     ], 40),
]
SHORE_EXPLODED = ("3.1b", "Field/shore/02 Shore Power exploded view.png",
                  "Exploded render: printed lid, interface board and printed case", [
                      ("Lid with two\nfan grilles", (1790, 968), (1690, 796)),
                      ("Interface board", (380, 1270), (503, 1484)),
                      ("Printed case", (1995, 1565), (1868, 1826)),
                  ], 68)
SHORE_PRINTING = ("I was encouraged to buy an off-the-shelf enclosure and argued for printing one. When the first board "
                  "needed its connectors flipped, we simply reprinted the box. A bulk order would have been scrap.")
SHORE_BOX_POINTS = ["Every connector is on one face, placed to match the board layout.",
                    "Prints without supports, with the logo built into the lid."]
SHORE_RENDER_NOTE = ("Pictures are renders of an earlier version, from before the USB-C output and relay port. "
                     "The supply and harness are not shown.")
SHORE_MINE = [
    "Contributed to schematic capture and layout of the board, and specced a few of its components.",
    "Proposed adding the XT30 after recognizing that our 24 V payloads' input range overlaps this supply. "
    "One box now supplies them too, which halved the number of variants to stock.",
    "Specced a fan and connector that plug into the supply's existing fan drive, instead of adding board complexity.",
    "Added a USB-C laptop charger output to reduce workspace and outlet clutter.",
    "Added an addressable relay port for automated power cycling as teams asked for it.",
    "Designed the 3D-printed enclosure and the harness.",
    "Used plug-in headers throughout, so technicians without specialist training could assemble it.",
    "Assembled 10 of the 15 units in circulation.",
]
SHORE_OTHERS = [  # who, what
    ("Ajinkya Kamat", ["The initial design, which ran the fans from a dedicated DC-DC converter."]),
    ("Off the shelf (COTS)", ["The 48 V, 150 W AC/DC supply."]),
]

# ------------------------------------------------------------------ Virtus
VIRTUS_MAKING = [
    ("PCB assembly", "I solder most prototype boards by hand, including fine-pitch QFN and TSSOP parts, and wrote illustrated guides that technicians now use to build them."),
    ("Enclosure assembly", "I crimp and route the harnesses, fit the bulkhead connectors, pot and seal what needs it, and install the finished boxes on the vessel."),
    ("Validation", "I bring new boards up on the bench, check their waveforms on the oscilloscope against the part ratings, and write the scripts that exercise finished boxes before they go on the vessel."),
]
VIRTUS_MAKING_PIC = ("4b", "Assembly bench with a board being hand-soldered")
VIRTUS_INVENTORY = (
    "I built the company's shared KiCad library: 147 entries, each tying an internal part number to a symbol, footprint and "
    "aligned 3D model. Choosing a connector also adds its housing and crimps to the parts list, the pieces that used to go "
    "missing from orders. Stock is tracked down to the drawer, and each assembly guide highlights the drawers a board needs, so a "
    "technician can go from a bare board to a full kit without asking. The tool that manages the library is "
    "<a href=\"https://github.com/TheGabem42/kicad-library-manager\">on GitHub</a>."
)
VIRTUS_INVENTORY_PIC = ("4c", "Labeled parts drawers beside an assembly guide showing the drawer map")

# ------------------------------------------------------------ project pages
# code is the page number inside its chapter; pics are lettered from it.
PROJECTS = [
    # ---- Formula SAE
    dict(slug="ampeater-evo", chapter="fsae", code="2.4", title="Ampeater Evo", table=True,
         card="UCI's first post-COVID reset electric car. Follow its 3 overhauls to its first podium. Click to read more.",
         lede="Over the course of 2 years, I led the electrical changes for two tractive battery upgrades, increasing voltage from 51 V to 86 V nominal and current from 300 A to 1200 A peak.",
         facts=[("Pack voltage", "51 V to 86 V"), ("Peak current", "300 A to 1200 A"), ("Top speed", "~60% higher"), ("SoCal Shootout 2024", "2nd place")],
         pics=["Evo on its second-generation electronics, driving at UCI before the Shootout"],
         sections=[("@table", None)]),

    dict(slug="safety-board", chapter="fsae", code="2.1", title="Safety board",
         lede="Three safety circuits (BSPD, latch and TSSI) and the car's power distribution on one board, consolidated in a single week over winter break.",
         natural=True,  # show the header photo uncropped
         facts=[("Board area", "67% smaller"), ("Components", "170"), ("Layers", "4"), ("Design time", "1 week")],
         pics=["The safety board with each function outlined: BSPD, latch, TSSI, power out, DC-DC converter, speaker amp and CCM helper"],
         sections=[
             ("Why", "<p>A late chassis change to pass the FSAE template check left far less room for the low-voltage electronics. Brake plausibility (BSPD), fault latching, status lights (TSSI) and power distribution each had their own board, and they no longer fit.</p>"),
             ("My scope", "<ul><li>The layout that puts the safety circuits and the DC-DC converter on one board.</li>"
                          "<li>Respecified several components for tighter packaging.</li>"
                          "<li>Its connectors and how they meet the harness.</li>"
                          "<li>The CCM helper: sensor connectors, filtering, a local ground and an amp module.</li></ul>"
                          "<p>Teammates designed the BSPD and TSSI circuits and the latch that is on the board now.</p>"),
             ("# Before and after", [
                 ("@sb_swap", None),
                 ("@sb_wires", None),
                 ("What I did", ["Completed the layout of 3 existing circuits and the DC-DC converter as a single dense 4-layer board.",
                                 "Designed around bulkheads and connector destinations, not connector functions.",
                                 "Keyed the shutdown connectors so a wiring mistake cannot bypass the safety loop.",
                                 "Added hardware low-pass filters to reduce sensor noise.",
                                 "Added a speaker amp module, which worked."]),
                 ("Result", ["Fits in the car after the chassis change.",
                             "Board area down 67%, from ~43,900 to 14,500 mm².",
                             "A single connector for each bulkhead.",
                             "No splices inside the enclosure.",
                             "Inspectors at Michigan checked that the shutdown circuit could not be bypassed."]),
             ]),
             ("# CCM helper", [
                 ("Why here?", "<p>A planned revision of the CCM, the car's main computer board, was cut, so the safety board took on its improvements.</p>"),
                 ("What we added", ["The sensor connectors.",
                                    "Extra hardware filtering: capacitors and series resistors on both pedal position sensors, both brake pressure sensors, four wheel and shock sensors and the speaker signal.",
                                    "An amp module, since the previous amp design didn't work."]),
                 ("The problem", "<p>The CCM takes its power from the safety board. When a pump or another output switched on, its current dropped voltage along the return wire, which shifted the CCM's ground against the board's and put an error on signals passing between them.</p>"),
                 ("The fix", "<p>A separate local ground on the safety board for the sensors and their filters: a quiet return to the CCM that carries no load current.</p>"),
                 ("@sb_ccm", None),
             ]),
             ("# The finished board", [("@sb_board", None)]),
             ("# My first latch design", [
                 ("What I did", "<p>I designed the first latch using SR latches, tested it on a breadboard and then built a soldered version.</p>"),
                 ("What came next", "<p>I passed the project to another member, who eventually redesigned it using simpler DPST relays. That is the latch on the board today.</p>"),
                 ("@sb_latch", None),
             ]),
         ]),
    dict(slug="high-voltage-board", chapter="fsae", code="2.2", title="High-voltage board",
         lede="I refreshed a teammate's precharge board into the one board inside the battery: precharge, ready-to-move, high-voltage fusing and CAN.",
         facts=[("Footprint", "56% smaller"), ("Voltage sense noise", "60 to 3 Vpp"), ("Sense SNR at 420 V", "17 to 43 dB"), ("Inline fuses", "7 down to 2"), ("Components", "150")],
         pics=["3D render of my refreshed high-voltage board"],
         header_class="natural cut",  # a transparent render: uncropped, with no box behind it
         sections=[
             ("@hvb_fixes", None),
             ("@hvb_after", None),
             ("@hvb_boards", None),
             ("What I did", ["Consolidated precharge, ready-to-move circuit, high-voltage fusing and the CAN wiring onto one 2-layer board.",
                             "Improved component quality and tighter layout resulted in voltage sense noise dropping from 60 V to 3 V peak to peak.",
                             "Added TVS, eliminating previous CAN transceiver failures.",
                             "Keyed the connectors so high and low voltage cannot be swapped.",
                             "Added safety daisy chain voltage (SDC) sense.",
                             "We added a low-input-bias-current voltage sense buffer (TLV2372).<ul><li>This allowed us to rework the divider resistance to over 50 MΩ during comp to meet the &gt;50 MΩ contactor leakage requirement and pass tech. (<a href=\"competition-debriefs.html#michigan\">Read about the other competition reworks here</a>.)</li></ul>"]),
             ("@hvb_mods", None),
             ("Result", "<p>Passed battery re-inspection at Michigan the next day, after a rework of its voltage dividers. SDC voltage sensing also helped find the fault that was stopping the car from starting: see <a href=\"competition-debriefs.html\">competition debriefs</a>.</p>"),
         ]),
    dict(slug="competition-debriefs", chapter="fsae", code="2.3", title="Competition debriefs",
         lede="What went wrong at each competition and what fixed it.",
         facts=[("SoCal Shootout 2024", "2nd place"), ("FSAE Michigan 2026", "Battery and mechanical passed")],
         jump={"SoCal Shootout 2024": "socal", "FSAE Michigan 2026": "michigan"},  # header entry -> section it scrolls to
         pics=["The team working on the car at night during competition week"],
         sections=[("@slide", None), ("@michigan", None)]),

    dict(slug="custom-bms", chapter="fsae", code="2.5", title="Custom battery management system",
         lede="A distributed battery management system, designed by a team of four to replace the car's off-the-shelf unit.",
         facts=[],
         pics=["The senior design team with its poster and hardware on the table",
               "Assembled monitoring board on the bench, two ICs side by side",
               "Board on the bench during testing, with a multimeter and test leads"],
         sections=[
             ("Why", "<p>The car's off-the-shelf Orion BMS 2 took up ~20% of the high-voltage battery's volume, needed more than 400 hand crimps and meant routing over 200 high-voltage wires.</p>"),
             ("What I did", ["Did the 4-layer layout of the BMS board and hand-soldered it.",
                             "Soldered six TI BQ79656-Q1 monitoring ICs by hand, each a 64-pin HTQFP (10\u00a0×\u00a010 mm, 0.5 mm pitch)."]),
             ("Results", ["Got the chip to wake.",
                          "Verified that signals crossed the isolation.",
                          "The chip did not respond. Possible causes: a missing protection resistor or a poor ground tie."]),
             ("What I learned", ["Practiced PCB design in Altium.",
                                 "Learned to use rooms to repeat chunks of a circuit."]),
             ("@bms_poster", None),
         ]),

    dict(slug="esf", chapter="fsae", code="2.6", title="Electrical Systems Forms", compact=True,
         lede="Formula SAE makes every electric team prove on paper that its car is safe. Here are two of ours to download.",
         facts=[],
         pics=["The schematic of the inside of the battery, from the 2026 form"],
         sections=[("@forms", None), ("@schematics", None)]),

    # ---- PEV
    dict(slug="scooter-battery", chapter="pev", code="5.1", title="Scooter battery build",
         lede="Stripping down a pink electric scooter and building it a new lithium-ion pack from individual cells.",
         facts=[],
         pics=["Finished battery pack in its holders, insulated and wired",
               "Cells in their holders joined with copper busbars",
               "The pack opened out, showing the cells and balance wiring"],
         sections=[
             ("The pack", ["Cylindrical lithium-ion cells held in black cell holders and joined with copper busbars.",
                           "Insulated with polyimide tape and insulating sheet.",
                           "Balance wires brought out from each group.",
                           "Built in sections that fold together to fit the space."]),
         ]),

    # ---- Field AI
    dict(slug="shore-power", chapter="field", code="3.1", title="Shore Power",
         lede="A bench supply that gives a robot payload power and Ethernet from one front panel. I contributed to the board, designed the enclosure and harness, and assembled 10 of the 15 units.",
         facts=[("Units in use", "15"), ("Assembled by me", "10"), ("Output", "48 V DC, 150 W"), ("Board", "165 × 29 mm, 2-layer"), ("Enclosure", "173 × 114 × 71 mm, printed")],
         pics=["Render of the Shore Power box: two fan grilles on the lid; Ethernet, DB25, XT30, mains inlet and switch on the front"],
         header_class="natural cut",  # a transparent render: uncropped, with no box behind it
         sections=[
             ("Why", "<p>Technicians needed to power a payload and connect it to a network on the bench, and to build more of these units themselves.</p>"),
             ("How it works", "<p>A switched inlet feeds a COTS 48 V AC/DC supply inside the box. The interface board supplies 48 V and breaks out Ethernet for Boston Dynamics Spot payloads through one DB25 connector, and Unitree payloads with an XT30 for power only.</p>"),
             ("@shore_who", None),
             ("@shore_board", None),
             ("Board layout", ["Mains stays at one end, at least 5.4 mm from any low-voltage copper.",
                               "48 V reaches the payload over four DB25 pins, with four more for the return.",
                               "All eight Ethernet traces are 37.0 mm, matched within 0.05 mm, on one layer with no vias."]),
             ("@shore_box", None),
         ]),
    dict(slug="gps", chapter="field", code="3.2", title="GPS accuracy",
         lede="Our payloads could not hold a usable position. I traced it to the USB cameras, then fixed it with fiber cables and shielding.",
         facts=[("GNSS covariance", "30+ m to under 1 m"), ("Payloads built", "4"), ("Build rate", "1 to 2 per week")],
         pics=["Me tuning a GPS payload on an outdoor test bench, with foil shielding over its front camera"],
         sections=[
             ("Why", "<p>The project called for navigating by GPS waypoints, and reported covariance was above 30 m. Until that was fixed, the software team could not move forward.</p>"),
             ("@step", dict(id="antennas", title="Antennas and ground planes",
                 text=["Specced and experimented with various antennas.",
                       "Fabricated metal ground planes to go under them, and tried different shapes and positions."],
                 photos=[("3.2c", "Two antennas on different ground planes, with a third plate being tried by hand")], side=True)),
             ("@step", dict(id="cameras", title="Biggest findings: USB cameras, fiber and shielding",
                 text=["I tracked the interference down to the payload's USB 3 cameras. USB 3 is a known source of radio noise.",
                       "Replaced the copper USB cables with fiber. Copper can radiate noise along its whole length, while fiber carries the data as light.",
                       "Added shielding."],
                 photos=[("3.2d", "Foil shielding over the front camera during testing, below the GPS antenna")], side=True)),
             ("@step", dict(id="grounding", title="Grounding, and what I know now",
                 text=["I bonded the plates and cameras to the robot body, scraping off paint where the contact had to be good, and ran a wire from there to electrical ground.",
                       "I now recognize that the connection to electrical ground was not needed. A ground plane works by being a conductive surface under the antenna, whether or not it is wired to the circuit's ground."],
                 photos=[("3.2b", "My grounding sketch from the time. Orange: bolted through paint (weak ground). Pink: bolted with the paint removed (strong ground). "
                                  "Green: ground wire. Magenta: shielded USB cable. Blue: RealSense cameras.")], h=520)),
             ("Result", "<p>I turned the prototype into a repeatable build, then made and tuned four payloads. All four consistently reported under 1 m.</p>"),
         ]),
    dict(slug="lidar-noise", chapter="field", code="3.3", title="LiDAR noise",
         lede="The working theory was electrical noise on the power bus. Measurements pointed somewhere else.",
         facts=[("Suspected", "Power bus noise"), ("Actual causes", "Vibration, dirty lens, close objects")],
         pics=["Oscilloscope capture of the power bus with the payload running", "Oscilloscope capture of the bus on a slower timebase", "Point cloud showing the ghost points"],
         sections=[
             ("The theory", "<p>LiDAR data was noisy, and the software team suspected the payload's power was causing it.</p>"),
             ("The test", "<p>I put an oscilloscope on the power bus and captured its noise with the payload running. What was on the bus did not explain what the LiDAR was reporting, so I looked at the sensor's surroundings instead.</p>"),
             ("What it was", ["The noise came from vibration while the robot walked.", "The ghost points came from dirt on the lens and from objects too close to it."]),
             ("Result", "<p>The captures took the power system off the list of suspects.</p>"),
         ]),
    dict(slug="robot-shutdowns", chapter="field", code="3.4", title="Robot shutdowns",
         lede="Robots were shutting down in use, and current spikes were getting the blame.",
         facts=[("Suspected", "Current spikes"), ("Actual cause", "Overheating internal sensor")],
         pics=["Electronic load pulling ~140 W from the robot's battery, with battery temperatures on the phone", "Electronic load carried alongside the robot for an outdoor test"],
         sections=[
             ("The theory", "<p>Our quadrupeds were shutting down, and the suspicion was that the payload drew more current than the robot's battery could supply.</p>"),
             ("The test", ["Loaded the battery with an electronic load and measured how far its voltage sagged.", "Took the test outside with the robot as well as on the bench.", "Watched the battery's own temperature readings throughout."]),
             ("What it was", "<p>The supply could deliver more current than the payload needed. The shutdowns came from a temperature sensor inside the robot that its interface does not show to the user.</p>"),
             ("Result", "<p>The sensor belongs to the robot, so we could not change it. Knowing the real limit still ended the search for a power fault that was not there.</p>"),
         ]),
    dict(slug="humanoid-backpack", chapter="field", code="3.6", title="Humanoid backpack payload",
         lede="A stakeholder needed our payload on a humanoid robot. I repackaged the electronics into a backpack and shipped it in under a week.",
         facts=[("Requirements to shipped", "Under 1 week"), ("Worked", "Independently")],
         pics=["The backpack open on the bench, with the payload enclosure's cover off"],
         sections=[
             ("What I did", ["Collected the requirements from the stakeholder.",
                             "Repackaged the payload electronics into a backpack.",
                             "Ran it on my own, from requirements to delivery."]),
             ("@step", dict(id="inside", title="What is inside",
                 text=["The payload computer, power distribution board, network switch and cooling fans, in one enclosure.",
                       "A cellular router.",
                       "An antenna, in the white housing."],
                 photos=[("3.6b", "The same backpack with the enclosure closed up")], side=True, h=520)),
         ]),
    dict(slug="board-repair", chapter="field", code="3.5", title="Power board debugging and repair",
         lede="Keeping payloads shipping by repairing power distribution boards (PDBs) when replacements were scarce.",
         facts=[("Boards recovered", "10+"), ("Value", "~$15K")],
         pics=["Power distribution board, top side", "Tray of boards waiting for test", "Replacement microcontroller or trace repair under magnification"],
         sections=[
             ("Why", "<p>Every payload needs a PDB, and during a production ramp we could not get enough of them. I did not design this board, but I became one of the two people at the company who knew it best.</p>"),
             ("Repairs", ["Replaced a 64-pin microcontroller and reflashed the firmware.",
                          "Rebuilt connectors that had torn their pads off, wiring straight to the surviving traces. One of those boards later came back from a customer still working.",
                          "Traced faults to the component, usually fixing them with the first part replaced."]),
             ("Fan control fault", "<p>A substitute fan stopped responding to speed commands. Its control input drew more current than the microcontroller pin could supply. I drove the line from a spare 5 V output instead, which restored control and protected the microcontroller before units shipped.</p>"),
             ("Sharing it", "<p>I walked coworkers through the board so repairs did not depend on me.</p>"),
         ]),

    # ---- Virtus: boards are 4.1 to 4.13, see BOARDS below
    dict(slug="actuator-control-box", chapter="virtus", code="4.15", title="Actuator control box",
         lede="Steering, bucket and throttle control for the vessel, taken from CAD to installation.",
         captions=True,
         facts=[("Custom parts", "26"), ("Actuators", "3"), ("Relays", "2")],
         pics=["Finished box with the lid off, three linear actuators and wiring visible", "Exploded CAD view of the enclosure and actuator mounts", "Spring coupler between the actuator and the throttle", "Box installed on the vessel"],
         sections=[
             ("Design", ["Modeled the enclosure and actuator mounts in SolidWorks: 22 sheet-metal parts and 4 printed ones.",
                         "Designed the <a href=\"#control-board\">breakout board</a> that connects the actuators and relays."]),
             ("Build", ["Crimped the Mini-Fit Jr. harness and fitted the bulkhead connectors.",
                        "Set the travel limits and calibrated all three actuators.",
                        "Ran the box through the <a href=\"burn-in-tool.html\">burn-in tool</a>, then installed it on the vessel."]),
             ("High idle", "<p>The engine idled too fast because the throttle actuator stopped just short of zero. I added a spring coupler, so the throttle now closes fully without the actuator forcing the linkage.</p>"),
             ("@step", dict(id="control-board", title="The control board", n=6,
                 text=["Routes control signals to steering, bucket and throttle.",
                       "MOSFET drivers switch two 30 A relays for ignition and start/stop.",
                       "Turned the connector latches outward after the first build, so the harness can be unplugged with the board mounted.",
                       "The hatch controller reuses it: swapping one vertical header for a right-angle one mirrors the pinout, so both systems share a harness and the layout did not change."],
                 renders=[("4.6a", "3D render of the actuator breakout")],
                 photos=[("4.6b", "CAD view of the board on its mount"),
                         ("4.6c", "The same board in the hatch controller, without relays")])),
         ]),

    dict(slug="flight-controller", chapter="virtus", code="4.7", title="Flight controller electronics",
         lede="Everything between the vessel and its flight controller. It started as one serial converter and ended as a single module.",
         facts=[("Board designs", "6"), ("Merged into the module", "4"), ("Designed", "September to November 2026")],
         cover=("4.7a", "3D render of the input module"), header_class="natural cut", pics=[],
         sections=[
             ("@step", dict(id="problem", title="The problem", text="",
                 photos=[("4.12c", "The flight controller box wired by hand, with splices and an external DC-DC converter. My early converter board is included in this image, at the top right.")], h=700)),
            ("@timeline", [("Early September", "RS-232 converter v1", "rs232", "rs"), ("Early September", "RS-232 converter v2", "rs232-isolated", "rsiso"),
                            ("Mid October", "CAN isolator", "can-isolator", "can"), ("Late October", "Power input", "power-input", "power"),
                            ("Late October", "Bulkheads", "bulkheads", "bulk"), ("Early November", "Input module", "input-module", "fc")]),
             ("@group", dict(id="rs232", when="Early September", title="RS-232 to TTL level shifter", steps=[
                 dict(id="rs232-before", level=3, title="What it replaced",
                      text="<ul><li>An off-the-shelf breakout board and adapter</li></ul>"
                           "<h3>Why it needed replacing</h3>"
                           "<ul><li>Dupont connectors lack a mechanical locking mechanism</li>"
                           "<li>Screw terminals can back out</li>"
                           "<li>Easy to misconnect screw terminals</li>"
                           "<li>Physically bulky implementation</li></ul>",
                      photos=[("4.12d", "Before: a breakout board on a screw-terminal adapter")], side=True),
                 dict(id="rs232-v1", level=3, title="RS-232 converter v1", n=12,
                      text=["My first board at Virtus, designed in two days.",
                            "A MAX3243 converts RS-232 to logic-level serial, behind a sealed M12 connector. It is the same chip the adapter above used.",
                            "With no screw terminals, it is more reliable and easier to assemble."],
                      compare=[("4.12a", "Top of v1"), ("4.12b", "Bottom of v1")]),
                 dict(id="rs232-isolated", level=3, title="RS-232 converter v2", n=11,
                      text=["I recognized a ground loop, so I made an isolated version.",
                            "An ADM3251E isolates both the signal and its power in one chip, with headers to bypass the isolation.",
                            "The BOM got simpler: the new IC needs only 6 passives, all the same 100 nF capacitor, against 7 passives in three values on v1. That was great, since I was hand-assembling v2 for a time."],
                      compare=[("4.11a", "Top of v2"), ("4.11b", "Bottom of v2")]),
             ])),
             ("@step", dict(id="functions", title="What the input module does",
                 text="<p>The isolated converter above (v2) and the three boards that follow were merged into one input module at the end of this page. This is where each of them ended up.</p>",
                 compare=[("4.7c", "Front of the input module"), ("4.7d", "Back of the input module")])),
             ("@step", dict(id="can-isolator", when="Mid October", title="CAN isolator", n=10,
                 text=["The same treatment for CAN: an isolated repeater based on TI's TIDA-01487 reference design.",
                       "I moved it from Altium to a 4-layer KiCad layout. It passes traffic both ways with no electrical connection between the two sides."],
                 callout=("A whole enclosure removed", "The old CAN isolator needed its own 213 × 118 × 54 mm box, not counting its feet. The circuit is now one corner of the input module."),
                 compare=[("4.10a", "Top of the CAN isolator"), ("4.10b", "Bottom of the CAN isolator")],
                 photos=[("4.10c", "The old CAN isolator box on the vessel, outlined")], h=390)),
             ("@step", dict(id="power-input", when="Late October", title="Power input", n=4,
                 text=["Two isolated DC-DC converters make two 5 V supplies from 9 to 36 V.",
                       "They keep noise and faults on the vessel's supply away from the controller."],
                 compare=[("4.4a", "Top of the power input board"), ("4.4b", "Bottom of the power input board")])),
             ("@step", dict(id="bulkheads", when="Late October", title="Bulkheads", n=8,
                 text=["It’s just a connectorized passthrough.",
                       "Each board connector matches its device’s pinout.",
                       "5 of 7 harnesses were replaced with off-the-shelf (COTS) cables, and the other 2 are made by inserting pre-crimped leads. Before, the wires were spliced one by one."],
                 compare=[("4.8d", "Front of the bulkhead board"), ("4.8e", "Back of the bulkhead board")],
                 photos=[("4.8c", "Before: an M12 pigtail wired by hand"),
                         ("4.8b", "Sealed connectors on the flight controller box on the vessel")], h=320)),
            ("@step", dict(id="input-module", when="Early November", title="Input module", n=7,
                 text=["Separate boards still meant harnesses between them, so I merged the bulkheads, power input, isolated RS-232 and CAN isolator into one.",
                       "Done in under a day by reusing the routed circuits from all four.",
                       "Removed three boards, the harnesses between them and a separate converter mount."],
                 renders=[("4.7a", "3D render of the input module")],
                 photos=[("4.7e", "Three input modules built and harnessed on the bench")])),
         ]),

    dict(slug="trickle-charger", chapter="virtus", code="4.1", title="6S trickle charger",
         lede="A charger for the six-cell drone batteries: my own charger, balance and connector boards in place of wired-together modules.",
         facts=[("Input", "18 to 32 V"), ("Output", "25.2 V, 2 A"), ("Boards", "3")],
         cover=("4.1f", "3D render of the balance board stacked on the charger board"), header_class="natural cut", pics=[],
         sections=[
             ("@tc_blocks", None),
             ("@step", dict(id="before", title="What it replaced",
                 text=["Off-the-shelf charger and protection modules, wired together by hand.",
                       "Its voltage was not stable across temperature: we saw 5+ V when heating the PCB.",
                       "The off-the-shelf protection board only cut off on individual cell overvoltage. It did no balancing.",
                       "It needed one DC-DC converter per battery, which took up a lot of space."],
                 callout=("Both fixed on my board", "It balances the cells, and its cell overvoltage cutoff is rated to drift very little: ±10 mV at 25 °C and ±40 mV from −40 to 85 °C (BQ77915 datasheet)."),
                 photos=[("4.1e", "The original trickle charger")], side=True)),
             ("@step", dict(id="charger", title="Charger board", n=1,
                 text=["Built around the LT8390, which can step the input up or down to hold the charge voltage.",
                       "Constant-current, constant-voltage charging at 300 kHz, with four 60 V MOSFETs.",
                       "Blank schematic to fabrication files in ~2 days. I hand-soldered the QFN-28 controller."],
                 renders=[("4.1a", "3D render of the charger board")])),
             ("@step", dict(id="balance-board", title="Balance board", n=2,
                 text=["Two BQ77915 protection ICs, stacked to cover six cells. It plugs straight onto the charger.",
                       "Controls charging only, so a protection trip cannot cut power to a drone in use.",
                       "An ideal-diode charge path wastes far less heat than a standard diode.",
                       "The ideal-diode driver also makes it stackable: batteries in parallel share one power supply without backfeeding each other.",
                       "Schematic to fabrication files in ~2 days. I hand-soldered the TSSOP-24 parts."],
                 renders=[("4.2a", "3D render of the balance board")])),
             ("@step", dict(id="adapter", title="Magnetic battery adapter", n=5,
                 text=["Adapts a six-cell battery to a magnetic connector.",
                       "The board is designed to avoid soldering to individual pins.",
                       "Designed in one evening."],
                 renders=[("4.5a", "3D render of the magnetic adapter")],
                 photos=[("4.5b", "The adapter on the charger's balance lead")], h=300)),
             ("@step", dict(id="bring-up", title="Bring-up and evaluation",
                 text=["Three of the first four boards worked at first power-up.",
                       "Only the most egregious ringing measurements are shown here. I checked that we did not exceed the maximum VGS or VDS.",
                       "I inferred that charger efficiency was high from how little it heated, with or without load, so I did not check for shoot-through.",
                       "With more time and a differential probe, I would love to verify that the dead time was accurate.",
                       "In hindsight, I would put the DC-DC driver under the switches. My longest gate trace was 40 mm, which was likely the cause of the excessive ringing."],
                 photos=[("4.1c", "Drain-source voltage on the oscilloscope"), ("4.1d", "Gate-source voltage on the oscilloscope")])),
             ("@step", dict(id="enclosure", title="In its enclosure",
                 text="<p>The charger and balance board stack inside one printed box, with the balance lead coming out of the side.</p>",
                 photos=[("4.1b", "The charger with the balance board stacked on top"),
                         ("4.2b", "Both boards inside the printed enclosure"),
                         ("4.2c", "The finished charger")])),
         ]),

    dict(slug="fuse-boards", chapter="virtus", code="4.3", title="Fuse boards",
         lede="Fused power distribution in three sizes: my own board in my own enclosure, replacing a commercial fuse block.",
         facts=[("Ports", "4, 6 or 8"), ("Crimps per box", "32 → 4")],
         cover=("4.3a", "3D render of the eight-port board"), header_class="natural cut", pics=[],
         sections=[
             ("@step", dict(id="previous", title="The previous design",
                 text=["Built around an off-the-shelf Blue Sea fuse block. I did the CAD for this box.",
                       "A pain to wire and crimp: 32 crimps in an eight-port box."],
                 photos=[("4.3e", "My CAD of the previous box with its fuse block"),
                         ("4.3b", "The previous eight-port box on the vessel"),
                         ("4.3f", "A previous eight-port box with the lid off, showing the hand-crimped wiring")], h=235)),
             ("@step", dict(id="board", title="The board",
                 text=["Blade fuses, an indicator LED and a sealed Deutsch connector on every port.",
                       "4 crimps per box now, however many ports.",
                       "Fuse boxes daisy-chain: power comes in one connector and leaves through the other to the next box.",
                       "The same channel design repeats across all three sizes."],
                 renders=[("4.3c", "3D render of the four-port board"), ("4.3d", "3D render of the six-port board"),
                          ("4.3a", "3D render of the eight-port board")])),
             ("@step", dict(id="enclosure", title="The enclosure",
                 text=["I designed the new box too, in lengths for 4, 6 and 8 ports.",
                       "A welded shell of 0.125 in 5052 aluminium, with a gasketed lid and a removable rear panel for the two power connectors."],
                 photos=[("4.3g", "The eight-port box, mounted flat"), ("4.3h", "Lid off: the board, its ports and the two power connectors")], h=290)),
         ]),

    dict(slug="navigation-breakout", chapter="virtus", code="4.9", title="Navigation breakout",
         lede="A breakout board for the navigation system, replacing a harness that was spliced by hand.",
         facts=[("Versions", "2"), ("Wire terminals", "24 → 12"), ("Board", "79 × 52 → 72 × 52 mm")],
         cover=("4.9a", "3D render of version 2"), header_class="natural cut", pics=[],
         sections=[
             ("What it does", "<p>The navigation sensor has one cable with 24 loose wires. The board turns the ones we use into three sealed connectors: power, Ethernet and RS-232 to the flight controller. Swapping a cable no longer means cutting and splicing.</p>"),
             ("@step", dict(id="version-1", when="September", title="Version 1: I forgot power",
                 text=["I rushed it. Every sensor wire got a terminal, but the power wire's terminal went nowhere: there was no connector to bring power in.",
                       "The boards were already made, so I bodged it. I fitted a Deutsch connector between the other two and wired it to the terminals by hand."],
                 callout=("The bodge worked", "Version 1 went on the vessel with its added power connector."),
                 photos=[("4.9d", "Version 1 with the lid off. The gray connector in the middle is the fix"),
                         ("4.9b", "Version 1 on the vessel, with all three cables plugged in")], h=400)),
             ("@step", dict(id="version-2", when="October", title="Version 2: done properly",
                 text=["Power has its own connector, soldered to the board with the other two.",
                       "Only the 12 wires we use get a terminal, so one of the two terminal blocks is gone.",
                       "Every terminal has its wire color printed beside it, so the box can be wired without a drawing.",
                       "The Ethernet wires stay in their pairs, with under 20 mm of trace between terminal and connector."],
                 compare=[("4.9c", "Version 1"), ("4.9f", "Version 2, at the same scale")])),
             ("@step", dict(id="enclosure", title="The enclosure",
                 text=["A bent sheet-metal box, 133 × 78 × 44 mm, designed around the board.",
                       "All three connectors come through one wall. The sensor cable enters through a sealed gland on the other side.",
                       "The box is made to be potted: filled with compound to keep water out."],
                 photos=[("4.9g", "CAD of the version 2 box with the lid off"),
                         ("4.9e", "Version 2: the box, an assembled board and a bare one")], h=400)),
         ]),

    dict(slug="sheet-metal-enclosures", chapter="virtus", code="4.16", title="Sheet-metal enclosures",
         lede="Bent-metal boxes for the vessel's electronics, designed in SolidWorks and formed on the press brake.",
         facts=[("Actuator box", "691 × 267 × 123 mm"), ("Compute box", "333 × 285 × 98 mm"), ("Navigation box", "133 × 78 × 44 mm")],
         pics=["Bending an enclosure part on the press brake", "Compute box with its connector panel fitted", "Exploded CAD view of the navigation box", "Finished boxes installed on the vessel"],
         sections=[
             ("Design", "<p>Each box starts from the board and connectors it has to hold. I model the bends, flanges, mounting points and panel cutouts in SolidWorks, and keep a library of standard connector cutouts so every box uses the same ones.</p>"),
             ("Manufacturing", "<p>I form the parts on the press brake, then assemble and seal the box.</p>"),
             ("What I have built", ["Actuator control box: three linear actuators, a control board and splash-guarded connectors.",
                                    "Compute box: a computer, video capture and USB hub on printed carriers inside six sheet-metal parts.",
                                    "Navigation box: a potted breakout board in a sealed enclosure."]),
         ]),
    dict(slug="burn-in-tool", chapter="virtus", code="4.17", title="Burn-in test tool",
         lede="A Python tool that works every actuator and relay over CAN before a box goes on the vessel.",
         facts=[("Language", "Python"), ("Interface", "USB to CAN"), ("Platforms", "Mac and Windows")],
         pics=["Screenshot of the burn-in tool while a test is running", "Actuator box connected to a laptop on the bench"],
         figure="burnin",
         sections=[
             ("Why", "<p>Faults are far easier to fix on the bench than on the water, so each box works through all of its outputs before it is installed.</p>"),
             ("What it does", ["Waits for the hardware, then starts the cycle on its own and prints each step.",
                               "Sweeps each actuator, then switches each relay, and repeats until stopped.",
                               "Stops sending commands if the connection drops, and only lets one session control the box at a time.",
                               "Offers a manual mode with a slider for each actuator."]),
             ("The fun part", "<p>For the final soak test it can play “Never Gonna Give You Up” on three actuators and two relays, in time with the music.</p>"),
         ]),
]

# ------------------------------------------------------------ Virtus boards
# n, slug, title, one-line purpose, layers, [(w, h) in mm], parts, lede, bullets, extra section or None, pics
# The picture of all the boards on the Virtus chapter, one entry per panel: (heading, note, [tiles]).
# A tile is (board number, picture in photos/boards, label, line under it or None for the board's purpose).
# When every tile in a panel opens the same page, hovering one highlights the panel.
BOARD_GROUPS = [
    ("Flight controller", "In design order. The module at the end merged the four before it.", [
        (12, "rs", "RS-232 converter v1", None),
        (11, "rsiso", "RS-232 converter v2", None),
        (10, "can", "CAN isolator", None),
        (4, "power", "Power input", None),
        (8, "bulk", "Bulkheads", None),
        (7, "fc", "Input module", None),
    ]),
    ("Trickle charger", "Charger, balance board and battery adapter.", [
        (1, "charger", "Charger", None),
        (2, "bms", "Balance board", None),
        (5, "adapter", "Magnetic adapter", None),
    ]),
    ("Fuse boards", "One channel design, three sizes.", [
        (3, "fuse4", "4 ports", "145 × 97 mm"),
        (3, "fuse6", "6 ports", "216 × 97 mm"),
        (3, "fuse8", "8 ports", "287 × 97 mm"),
    ]),
    ("Vessel controls", "Actuators, navigation and radio.", [
        (6, "vibe", "Actuator breakout", None),
        (9, "ins", "Navigation breakout", None),
        (13, "tx", "Transmitter splitter", None),
    ]),
]

# Boards that live on a project page: number -> (page, place on the page). The rest get their own page.
BOARD_HOME = {
    12: ("flight-controller", "rs232"), 11: ("flight-controller", "rs232-isolated"), 10: ("flight-controller", "can-isolator"),
    4: ("flight-controller", "power-input"), 8: ("flight-controller", "bulkheads"), 7: ("flight-controller", "input-module"),
    1: ("trickle-charger", "charger"), 2: ("trickle-charger", "balance-board"), 5: ("trickle-charger", "adapter"),
    3: ("fuse-boards", "board"),
    6: ("actuator-control-box", "control-board"),
    9: ("navigation-breakout", ""),
}

BOARDS = [
    dict(n=1, title="6S battery charger", purpose="Charges a six-cell drone battery from a 24 V supply",
         layers=4, size=[(75.08, 52.57)], parts="36"),
    dict(n=2, title="6S battery management board", purpose="Protects and balances the battery while it charges",
         layers=2, size=[(52.25, 47.43)], parts="59"),
    dict(n=3, title="Fuse boards", purpose="Fused power distribution with 4, 6 or 8 ports",
         layers=2, size=[(145.25, 96.75), (216.25, 96.75), (286.6, 96.75)], parts="18 to 34"),
    dict(n=4, title="Flight controller power input", purpose="Two isolated 5 V supplies for the controller",
         layers=2, size=[(36.0, 82.0)], parts="10"),
    dict(n=5, title="Magnetic battery adapter", purpose="Magnetic connector for a six-cell battery",
         layers=2, size=[(20.5, 7.25)], parts="2"),
    dict(n=6, title="Actuator breakout", purpose="Connects three actuators and two relays to the CAN network",
         layers=2, size=[(71.35, 77.4)], parts="21"),
    dict(n=7, title="Flight controller input module", purpose="Four controller boards combined into one",
         layers=4, size=[(121.43, 53.61)], parts="53"),
    dict(n=8, title="Flight controller bulkheads", purpose="Brings sealed M12 connectors onto a board",
         layers=2, size=[(29.0, 66.8)], parts="7"),
    dict(n=9, title="Navigation breakout", purpose="Replaces a hand-spliced navigation harness",
         layers=2, size=[(52.02, 72.32)], parts="4"),
    dict(n=10, title="CAN isolator", purpose="Electrically isolated CAN repeater",
         layers=4, size=[(37.76, 20.4)], parts="26"),
    dict(n=11, title="Isolated RS-232 converter", purpose="Serial converter with isolated signal and power",
         layers=2, size=[(35.28, 20.8)], parts="13"),
    dict(n=12, title="RS-232 converter", purpose="Basic serial converter, my first board at Virtus",
         layers=2, size=[(31.16, 20.5)], parts="12"),
    dict(n=13, slug="transmitter-splitter", title="Transmitter splitter", purpose="Splitter for a radio transmitter module",
         layers=2, size=[(50.2, 55.8)], parts="46",
         lede="A layout revision for a radio transmitter splitter. It was not deployed.",
         facts=[],
         bullets=["I revised the layout, working from a colleague's schematic.", "Signal switching, supply supervision and regulation on two layers."],
         extra=None,
         pics=["3D render of the transmitter splitter", "Top view of the transmitter splitter"]),
]

# ------------------------------------------------------------------ footer
EDUCATION = "B.S. Electrical Engineering, circuit design specialization<br>University of California, Irvine, 2026"
TOOLS = [
    ("Design", "KiCad, Altium Designer, SolidWorks, Fusion 360"),
    ("Hardware", "Fine-pitch soldering and rework, oscilloscope, logic analyzer, crimping and harnessing, 3D printing"),
    ("Languages", "English and Portuguese (fluent), German and Spanish (conversational)"),
]

# ------------------------------------------------------------- safety board page
SB_SHOTS = [  # code, label, crop width in the source photo (keeps relative size), description
    ("2.1d", "Before: separate boards and a DC-DC brick", 730, "The old enclosure with each piece outlined: BSPD, DC-DC converter, latch, TSSI and power distribution"),
    ("2.1e", "After: one board", 410, "The new safety board with the same pieces outlined in the same colors, plus the CCM helper and speaker amp"),
]

SB_WIRES_NOTE = "Both of these have a lot of wires and suck to work on. But at least the safety board has significantly fewer connections to misconnect. And it fits in the car!"
SB_WIRES = [  # code, label, width over height (so both photos come out the same height), description
    ("2.1f", "Before: last year's car", 1.11, "Last year's low-voltage enclosure buried under its wiring"),
    ("2.1g", "After: this year's car", 2.0, "This year's enclosure with the safety board and its harness"),
]

SB_BOARD = [  # code, label, description
    ("2.1b", "Front", "The assembled board on the bench"),
    ("2.1h", "Back", "The underside of the assembled board"),
    ("2.1c", "Bare board (3D render)", "3D render of the bare board, with its labeled fuses and connectors"),
]

SB_LATCH_NOTE = "My slide on the first prototype: the IMD fault latch on a breadboard, the soldered version and the wiring diagram."
