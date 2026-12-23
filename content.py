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
               "I brought GNSS covariance from over 30 m to under 1 m on four payloads, and recovered 10+ boards worth about $15K."),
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
               "enclosures through installation on the vessel. I designed 16 PCB layouts in my first 8 weeks of board work."),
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
FSAE_TIMELINE = [
    ("2023 to 2024", "Did the electrical side of the team's first battery retrofit alone, taking an undocumented car from 48 V to 80 V."),
    ("November 2024", "Second place at the SoCal Shootout, the first podium in the program's history."),
    ("2025 to 2026", "Rebuilt the electrical team from 4 members to more than 15, teaching EV architecture, high- and low-voltage systems and PCB design."),
    ("June 2026", "Took UC Irvine's first electric car to FSAE Michigan and earned two technical inspection stickers."),
]
FSAE_ALSO = [
    ("Electrical Systems Form", "Wrote the program's first one, the safety document FSAE requires before an EV can compete. The judge's feedback was “well executed.”"),
    ("Charger board", "Simplified the charging cart's wiring enough that general members could build it. Jumpers choose whether the battery management system or the charger handles the J1772 handshake."),
    ("Driver interface board", "Specified it and mentored a mechanical engineer through their first PCB. It replaced loose buttons and LEDs that kept breaking, and had no failures all season."),
    ("PCB workflow", "Moved the team from emailed files to GitHub, with KiCad as the single parts list. Ordering errors dropped."),
]

# Ampeater Evo, generation by generation. Gen 0 is the car as found.
EVO_PACKS = [
    ("Gen 0", "2.4b", "A 51 V golf-cart battery, shown with its charger"),
    ("Gen 1", "2.4c", "Headway cylindrical cells, the first 80 V pack"),
    ("Gen 2", "2.4d", "An A123 module rated 85.8 V and 5.05 kWh"),
]
EVO_COMPARE = [  # title, photo shape, photos
    ("Battery", "r43", EVO_PACKS),
    ("High-voltage electronics", "sq", [
        ("Gen 1", "2.4e", "Battery management board and relay in a printed enclosure"),
        ("Gen 2", "2.4f", "Safety circuits and wiring together on one tray"),
    ]),
    ("Rear of the car", "sq", [
        ("Gen 0", "2.4g", "Twin motors and controllers before the rebuilds"),
        ("Gen 2", "2.4h", "The same end of the car after the second overhaul"),
    ]),
    ("At the track", "r32", [
        ("Gen 0", "2.4i", "Evo at the track in October 2023"),
        ("Gen 2", "2.4j", "The team with Evo at the SoCal Shootout"),
    ]),
]
EVO_SPECS = [  # what, gen 0, gen 1, gen 2
    ("Battery", "Allied golf-cart battery", "Headway 38120 cells", "A123 module"),
    ("Chemistry", "LiFePO4", "LiFePO4", "LiFePO4"),
    ("Nominal voltage", "51.2 V", "About 80 V", "85.8 V"),
    ("Capacity", "105 Ah", "8 Ah cells", "58.8 Ah"),
    ("Energy", "About 5 kWh", "—", "5.05 kWh"),
    ("Battery weight", "49 kg", "—", "45 kg"),
    ("BMS", "—", "JK smart BMS", "Orion BMS 2"),
]
EVO_SAME = "Unchanged throughout: two Motenergy ME1507 motors and two Kelly KLS96601 controllers, rated 24 to 96 V."

# ---------------------------------------------------------------- Field AI
FIELD_PROTOTYPE = dict(
    title="Humanoid backpack payload",
    text=("A stakeholder needed our payload on a humanoid robot. I collected the requirements, repackaged the "
          "electronics into a backpack, and shipped it in under a week."),
    pic=("3b", "Payload electronics opened up inside the backpack, compute and antenna visible"),
)
FIELD_ALSO = [
    ("Deployment support", "Supported the deployment team on site with customers, and hauled equipment to test sites and demos."),
    ("Off-road test days", "Drove the chase vehicle behind an autonomous side-by-side, recovered it when needed, mounted its PTZ camera, and kept the vehicles and test trailer in working order."),
    ("Manufacturing", "Built and tuned payloads, crimped and assembled cable harnesses, and tracked parts in InvenTree so builds stayed stocked."),
    ("Bring-up", "Brought up and debugged payloads over SSH on Linux, and validated cooling with CPU burn-in tests."),
]
FIELD_ALSO_PIC = ("3c", "Installing the PTZ camera on the off-road vehicle's roll cage")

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
    dict(slug="ampeater-evo", chapter="fsae", code="2.4", title="Ampeater Evo",
         lede="The car I learned on. Over two rebuilds it went from an undocumented 48 V car to an 86 V car that took the program to its first podium.",
         facts=[("Pack voltage", "51 V to 86 V"), ("Pack energy", "5 kWh, before and after"), ("Top speed", "About 60% higher"), ("SoCal Shootout 2024", "2nd place")],
         pics=["Evo on its second-generation electronics, driving at UCI before the Shootout"],
         sections=[
             ("Where it started", "<p>The car I joined in September 2023, generation 0 here, ran two motors from a 48 V golf-cart battery, and nobody had documented how it was wired.</p>"),
             ("@specs", None),
             ("@compare", None),
             ("Gen 1, 2023 to 2024", ["Did the electrical side of the first retrofit alone.",
                              "Traced the undocumented wiring and replaced large parts of it.",
                              "Compared and ranked battery cells against the car's requirements, then moved the car to 80 V with a new battery management system.",
                              "Designed, prototyped and tested the latch board that holds the car off after a fault.",
                              "Designed and printed enclosures for the electronics and moved the isolation contactors into their own modules."]),
             ("Gen 2, fall 2024", ["Led the electrical team through a second overhaul before the SoCal Shootout.",
                              "Changed to an A123 lithium iron phosphate pack monitored by an Orion BMS 2.",
                              "Integrated the safety circuits: latch board and reset buttons, insulation monitoring and emergency stop. A battery fault now opens the latch and stops charging.",
                              "Our embedded group logged both motor controllers and the battery over CAN, so faults could be traced at the track."]),
             ("What broke at the track", ["The precharge resistor overheated from current drawn at idle. We made the controllers programmable at idle and planned automatic precharge.",
                              "The battery management system faulted at low load. Reversing the current sensor polarity in software fixed it.",
                              "It faulted again after transport. Reseating the connectors cured it for good.",
                              "A motor cable beside a sensor wire caused interference.",
                              "Cells drifted out of balance and faulted during charging, so we stopped charging and let the system balance them.",
                              "The motor controllers kept cutting out. We limited them from 80 kW to 17 kW to keep running.",
                              "Crowded wiring made every one of these slower to find. We took that into the next car."]),
             ("Result", "<p>Evo passed technical inspection at the SoCal Shootout in November 2024 and finished second, the first podium in the program's history.</p>"),
         ]),

    dict(slug="safety-board", chapter="fsae", code="2.1", title="Safety board",
         lede="Four safety and power systems on one board, designed in a week when the space for electronics shrank.",
         facts=[("Board area", "67% smaller"), ("Components", "170"), ("Layers", "4"), ("Design time", "1 week")],
         pics=["Assembled safety board, three-quarter view", "Bare board from above, showing the split ground and labeled fuses", "Board installed in the car's low-voltage enclosure"],
         figure="safety",
         sections=[
             ("Why", "<p>A late chassis change to pass the FSAE template check left far less room for the low-voltage electronics. Brake plausibility (BSPD), fault latching, status lights (TSSI) and power distribution each had their own board, and they no longer fit.</p>"),
             ("What I did", ["Led the consolidation of all four systems, plus the DC-DC converter, onto one 4-layer board with two teammates.",
                             "Kept the return path for power loads separate from the quiet ground used by sensor inputs, so load current could not disturb the brake safety circuit.",
                             "Gave the brake current sensor its own regulator, away from the noisy 5 V telemetry rail.",
                             "Fused every circuit and printed fuse ratings and pinouts on the board, so a fault can be found at the track without a schematic.",
                             "Keyed the shutdown connectors so a wiring mistake cannot bypass the safety loop."]),
             ("Result", "<p>The board area fell from about 43,900 to 14,500 mm², and each bulkhead now has a single connector with no splices inside the enclosure. Inspectors at Michigan checked that the shutdown circuit could not be bypassed.</p>"),
         ]),
    dict(slug="high-voltage-board", chapter="fsae", code="2.2", title="High-voltage board",
         lede="Precharge, ready-to-move logic, fusing and distribution on one board inside the high-voltage enclosure.",
         facts=[("Footprint", "56% smaller"), ("Voltage noise", "60 to 3 Vpp"), ("Inline fuses", "7 down to 2"), ("Components", "150")],
         pics=["Assembled high-voltage board, three-quarter view", "Open high-voltage enclosure with the board wired in", "Plot of the voltage reading before and after the redesign"],
         sections=[
             ("Why", "<p>The precharge controller, ready-to-move board, fuse block and five CAN splices were spread through the enclosure, with wiring running between all of them. The previous season also had recurring CAN failures.</p>"),
             ("What I did", ["Took over the stalled design and merged everything into one 2-layer board. Every device now plugs into a connector.",
                             "Chose parts with lower offset and temperature drift for voltage sensing and reworked the routing. Peak-to-peak noise in the reading dropped from 60 V to 3 V.",
                             "Added surge protection (TVS) on the CAN lines. The recurring failures stopped.",
                             "Keyed the connectors so high and low voltage cannot be swapped."]),
             ("Result", "<p>The board passed battery inspection at Michigan. Its onboard voltage sensing also helped find the fault that was stopping the car from starting: see <a href=\"fsae-michigan.html\">FSAE Michigan</a>.</p>"),
         ]),
    dict(slug="fsae-michigan", chapter="fsae", code="2.3", title="FSAE Michigan",
         lede="UC Irvine's first electric entry, and two faults that had to be fixed at the competition.",
         facts=[("When", "June 2026"), ("Inspections passed", "Battery, mechanical"), ("Electrical team", "4 to 15+")],
         pics=["The team working on the car at night during competition week", "The car on the paddock with the driver seated", "Reworked voltage dividers on the high-voltage board, close up"],
         sections=[
             ("Battery leakage", "<p>We failed battery inspection on a new limit for leakage between the battery's poles. I reworked the voltage dividers on the high-voltage board to a much higher resistance. That only worked because I had specified an op-amp with very low input bias current, so the readings stayed accurate. We passed re-inspection the same day.</p>"),
             ("Precharge brownout", "<p>The car would not start: its low-voltage supply sagged during precharge. Using the voltage sensing on the high-voltage board, I traced the sag to an interlock carrying more than its rated current. Raising the low-voltage bus from 12 V to 14 V gave the inverter enough headroom, and the car started that night.</p>"),
             ("Result", "<p>Two inspection stickers in the program's first EV entry. A technical inspector called ours the “best Orion-based battery.”</p>"),
         ]),

    dict(slug="custom-bms", chapter="fsae", code="2.5", title="Custom battery management system",
         lede="A distributed battery management system, designed by a team of four to replace the car's off-the-shelf unit.",
         facts=[("Team", "4"), ("Battery", "420 V, 5 modules"), ("Layers", "4")],
         pics=["The senior design team with its poster and hardware on the table",
               "Assembled monitoring board on the bench, two ICs side by side",
               "Board on the bench during testing, with a multimeter and test leads"],
         sections=[
             ("Why", "<p>The car's off-the-shelf Orion BMS 2 took up about 20% of the high-voltage battery's volume, needed more than 400 hand crimps and meant routing over 200 high-voltage wires.</p>"),
             ("What I did", ["Designed the schematic and 4-layer layout of a prototype monitoring board.", "Hand-soldered the prototype."]),
             ("The system", "<p>One board per battery module, each with two TI BQ79656 monitoring ICs that measure cell voltages and temperatures and balance the cells. The boards daisy-chain to a controller through isolating transformers, and the controller talks to the car over CAN.</p>"),
             ("Team results", "<p>The system detected over-voltage, under-voltage, open-wire and temperature faults, balanced cells through discharge resistors and connected to the vehicle's CAN bus. The design would cut battery volume by 20% and the crimps to 20.</p>"),
         ]),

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
         lede="A bench supply that gives a robot payload power and Ethernet from one front panel. I designed the board, enclosure and harness.",
         facts=[("Units in use", "About 15"), ("Output", "48 V DC"), ("Enclosure", "173 × 114 × 71 mm, printed")],
         pics=["Finished Shore Power box, front panel with switch, Ethernet and power outputs", "Exploded view of the printed enclosure and interface board", "Interface board on its own", "Several finished units together"],
         sections=[
             ("Why", "<p>Technicians needed to power a payload and connect it to a network on the bench, and to build more of these units themselves.</p>"),
             ("How it works", "<p>A switched inlet feeds an internal AC/DC supply. My interface board routes the 48 V output and Ethernet to the payload connector, with a second connector for power only.</p>"),
             ("What I did", ["Designed the 2-layer interface board, the 3D-printed enclosure and the harness.",
                             "Used plug-in headers throughout, so technicians without specialist training could assemble it.",
                             "Found voltage overlaps between payloads, which halved the number of variants to stock.",
                             "Added USB-C output and a relay for automated power cycling as teams asked for them."]),
             ("Printing the box", "<p>I was encouraged to buy an off-the-shelf enclosure and argued for printing one. When the first board needed its connectors flipped, we simply reprinted the box. A bulk order would have been scrap.</p>"),
         ]),
    dict(slug="gps", chapter="field", code="3.2", title="GPS accuracy",
         lede="Finding out why the payloads could not hold a usable position, then building the fix into four of them.",
         facts=[("GNSS covariance", "30+ m to under 1 m"), ("Payloads built", "4"), ("Build rate", "1 to 2 per week")],
         pics=["Payload on the outdoor test bench with foil shielding fitted during tuning", "Sketch of the star-ground scheme between shield, plate and robot body", "Reported covariance before and after the fix", "Finished GPS payload mounted on the robot"],
         sections=[
             ("Why", "<p>The project called for navigating by GPS waypoints, and reported covariance was above 30 m. Until that was fixed, the software team could not move forward.</p>"),
             ("Finding the cause", "<p>I set up outdoors with a payload on the bench and worked quickly through antennas, ground planes, shield placement and grounding. The cause was interference from the payload's USB 3 cameras.</p>"),
             ("The fix", ["Fabricated shielding and ground planes.", "Tied the shields back to the chassis at a single star point.", "Turned the rough prototype into a build that could be repeated, then made and tuned four."]),
             ("Result", "<p>All four payloads reported under 1 m consistently.</p>"),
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
         pics=["Electronic load pulling about 140 W from the robot's battery, with battery temperatures on the phone", "Electronic load carried alongside the robot for an outdoor test"],
         sections=[
             ("The theory", "<p>Our quadrupeds were shutting down, and the suspicion was that the payload drew more current than the robot's battery could supply.</p>"),
             ("The test", ["Loaded the battery with an electronic load and measured how far its voltage sagged.", "Took the test outside with the robot as well as on the bench.", "Watched the battery's own temperature readings throughout."]),
             ("What it was", "<p>The supply could deliver more current than the payload needed. The shutdowns came from a temperature sensor inside the robot that its interface does not show to the user.</p>"),
             ("Result", "<p>The sensor belongs to the robot, so we could not change it. Knowing the real limit still ended the search for a power fault that was not there.</p>"),
         ]),
    dict(slug="board-repair", chapter="field", code="3.5", title="Power board debugging and repair",
         lede="Keeping payloads shipping by repairing power distribution boards (PDBs) when replacements were scarce.",
         facts=[("Boards recovered", "10+"), ("Value", "About $15K")],
         pics=["Power distribution board, top side", "Tray of boards waiting for test", "Replacement microcontroller or trace repair under magnification"],
         sections=[
             ("Why", "<p>Every payload needs a PDB, and during a production ramp we could not get enough of them. I did not design this board, but I became one of the two people at the company who knew it best.</p>"),
             ("Repairs", ["Replaced a 64-pin microcontroller and reflashed the firmware.",
                          "Rebuilt connectors that had torn their pads off, wiring straight to the surviving traces. One of those boards later came back from a customer still working.",
                          "Traced faults to the component, usually fixing them with the first part replaced."]),
             ("Fan control fault", "<p>A substitute fan stopped responding to speed commands. Its control input drew more current than the microcontroller pin could supply. I drove the line from a spare 5 V output instead, which restored control and protected the microcontroller before units shipped.</p>"),
             ("Sharing it", "<p>I walked coworkers through the board so repairs did not depend on me.</p>"),
         ]),

    # ---- Virtus: boards are 4.1 to 4.14, in the order of BOARDS below
    dict(slug="actuator-control-box", chapter="virtus", code="4.15", title="Actuator control box",
         lede="Steering, bucket and throttle control for the vessel, taken from CAD to installation.",
         facts=[("Custom parts", "26"), ("Actuators", "3"), ("Relays", "2")],
         pics=["Finished box with the lid off, three linear actuators and wiring visible", "Exploded CAD view of the enclosure and actuator mounts", "Spring coupler between the actuator and the throttle", "Box installed on the vessel"],
         sections=[
             ("Design", ["Modeled the enclosure and actuator mounts in SolidWorks: 22 sheet-metal parts and 4 printed ones.",
                         "Designed the <a href=\"actuator-breakout.html\">breakout board</a> that connects the actuators and relays."]),
             ("Build", ["Crimped the Mini-Fit Jr. harness and fitted the bulkhead connectors.",
                        "Set the travel limits and calibrated all three actuators.",
                        "Ran the box through the <a href=\"burn-in-tool.html\">burn-in tool</a>, then installed it on the vessel."]),
             ("High idle", "<p>The engine idled too fast because the throttle actuator stopped just short of zero. I added a spring coupler, so the throttle now closes fully without the actuator forcing the linkage.</p>"),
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
BOARD_GROUPS = [
    ("Power and batteries", [1, 2, 3, 4, 5]),
    ("Vessel interfaces", [6, 7, 8, 9]),
    ("Communications", [10, 11, 12, 13, 14]),
]
BOARDS = [
    dict(n=1, slug="battery-charger", title="6S battery charger", purpose="Charges a six-cell drone battery from a 24 V supply",
         layers=4, size=[(75.08, 52.57)], parts="36",
         lede="A buck-boost charger for six-cell lithium-ion drone batteries, from blank schematic to fabrication files in about two days.",
         facts=[("Input", "18 to 32 V"), ("Output", "25.2 V, 2 A")],
         bullets=["Built around the LT8390, which can step the input up or down to hold the charge voltage.",
                  "Constant-current, constant-voltage charging at 300 kHz, with four 60 V MOSFETs.",
                  "Hand-soldered the QFN-28 controller."],
         extra=("Bring-up", "<p>Three of the first four boards worked at first power-up. I measured ringing at the MOSFET gates and across drain and source on the oscilloscope and confirmed both stayed within the part ratings.</p>"),
         pics=["Charger with the battery management board stacked on top", "Oscilloscope showing the switching waveform beside the board under test"]),
    dict(n=2, slug="battery-management", title="6S battery management board", purpose="Protects and balances the battery while it charges",
         layers=2, size=[(52.25, 47.43)], parts="59",
         lede="Cell protection and balancing for the six-cell battery. It plugs straight onto the charger.",
         facts=[],
         bullets=["Two BQ77915 protection ICs, stacked to cover six cells.",
                  "Controls charging only, so a protection trip cannot cut power to a drone in use.",
                  "An ideal-diode charge path wastes far less heat than a standard diode.",
                  "Schematic to fabrication files in about two days. I hand-soldered the TSSOP-24 parts."],
         extra=None,
         pics=["Battery management board, component side", "Charger and management board stacked inside the printed enclosure"]),
    dict(n=3, slug="fuse-boards", title="Fuse boards", purpose="Fused power distribution with 4, 6 or 8 outputs",
         layers=2, size=[(145.25, 96.75), (216.25, 96.75), (286.6, 96.75)], parts="18 to 34",
         lede="Power distribution in three sizes. A light at each output shows whether its fuse is good.",
         facts=[],
         bullets=["Blade fuses, an indicator LED and a sealed Deutsch connector on every output.",
                  "The same channel design repeats across all three sizes."],
         extra=("A shared mistake", "<p>I found an LED polarity error that affected all three sizes. I corrected it in the part library, where it started, then added an automatic polarity check to our fabrication export so it cannot come back.</p>"),
         pics=["Eight-output fuse board", "Six-output fuse box installed on the vessel"]),
    dict(n=4, slug="controller-power-input", title="Flight controller power input", purpose="Two isolated 5 V supplies for the controller",
         layers=2, size=[(36.0, 82.0)], parts="10",
         lede="Isolated power for the vessel's flight controller, the computer that controls it.",
         facts=[],
         bullets=["Two isolated DC-DC converters keep noise and faults on the vessel's supply away from the controller.",
                  "Later merged into the <a href=\"controller-input-module.html\">flight controller input module</a>."],
         extra=None,
         pics=["Power input board, three-quarter view", "Board inside the flight controller box"]),
    dict(n=5, slug="battery-adapter", title="Magnetic battery adapter", purpose="Magnetic connector for a six-cell battery",
         layers=2, size=[(20.5, 7.25)], parts="2",
         lede="The smallest board of the set, designed in one evening.",
         facts=[],
         bullets=["Adapts a six-cell battery to a magnetic connector.", "Comes with a printed boot, so the back can be potted."],
         extra=None,
         pics=["Adapter board beside a coin for scale", "Adapter in its potting boot"]),
    dict(n=6, slug="actuator-breakout", title="Actuator breakout", purpose="Connects three actuators and two relays to the CAN network",
         layers=2, size=[(71.35, 77.4)], parts="21",
         lede="The control board inside the actuator box, reused as the hatch controller.",
         facts=[],
         bullets=["Routes control signals to steering, bucket and throttle.",
                  "MOSFET drivers switch two 30 A relays for ignition and start/stop.",
                  "Turned the connector latches outward after the first build, so the harness can be unplugged with the board mounted."],
         extra=("One board, two jobs", "<p>The hatch controller needed the same circuit with a mirrored pinout. Swapping one vertical header for a right-angle one did that, so both systems share a harness and the layout did not change.</p>"),
         pics=["Actuator breakout board, three-quarter view", "Board mounted in the actuator control box"]),
    dict(n=7, slug="controller-input-module", title="Flight controller input module", purpose="Four controller boards combined into one",
         layers=4, size=[(121.43, 53.61)], parts="53",
         lede="Four separate boards around the flight controller, merged into one in under a day.",
         facts=[("Boards replaced", "4")],
         bullets=["Combines the <a href=\"controller-bulkheads.html\">bulkhead connectors</a>, <a href=\"controller-power-input.html\">power input</a>, <a href=\"rs232-isolated.html\">isolated RS-232</a> and <a href=\"can-isolator.html\">CAN isolator</a>.",
                  "Reused the routed circuits from all four, so the new layout started from proven work.",
                  "Removed three boards, the harnesses between them and a separate converter mount."],
         extra=None,
         pics=["Input module, three-quarter view", "CAD view of the module inside the flight controller box"]),
    dict(n=8, slug="controller-bulkheads", title="Flight controller bulkheads", purpose="Brings sealed M12 connectors onto a board",
         layers=2, size=[(29.0, 66.8)], parts="7",
         lede="Panel connectors soldered to a board instead of wired by hand.",
         facts=[],
         bullets=["Carries the flight controller's sealed M12 connectors through the enclosure wall.",
                  "Later merged into the <a href=\"controller-input-module.html\">flight controller input module</a>."],
         extra=None,
         pics=["Bulkhead board with its M12 connectors", "Connectors on the outside of the flight controller box"]),
    dict(n=9, slug="navigation-breakout", title="Navigation breakout", purpose="Replaces a hand-spliced navigation harness",
         layers=2, size=[(52.02, 72.32)], parts="4",
         lede="A breakout board for the inertial navigation system, replacing a harness that was spliced by hand.",
         facts=[("Revisions", "2")],
         bullets=["Brings power, Ethernet and RS-232 to sealed connectors in a potted enclosure.",
                  "Version 2 is shorter and drops one of the two terminal blocks.",
                  "Wire colors are printed beside every terminal, so it can be wired without a drawing."],
         extra=None,
         pics=["Version 1 and version 2 side by side", "Finished navigation box installed on the vessel"]),
    dict(n=10, slug="can-isolator", title="CAN isolator", purpose="Electrically isolated CAN repeater",
         layers=4, size=[(37.76, 20.4)], parts="26",
         lede="An isolated CAN repeater, ported from a Texas Instruments reference design into KiCad.",
         facts=[],
         bullets=["Based on TI's TIDA-01487, moved from Altium to a 4-layer KiCad layout.",
                  "Passes CAN traffic both ways with no electrical connection between the two sides."],
         extra=None,
         pics=["CAN isolator, three-quarter view", "CAN isolator, top view with the isolation gap visible"]),
    dict(n=11, slug="rs232-isolated", title="Isolated RS-232 converter", purpose="Serial converter with isolated signal and power",
         layers=2, size=[(35.28, 20.8)], parts="13",
         lede="RS-232 to logic-level serial, with isolation, for the flight controller box.",
         facts=[],
         bullets=["Uses the ADM3251E, which isolates both the signal and its power in one chip.",
                  "Later merged into the <a href=\"controller-input-module.html\">flight controller input module</a>."],
         extra=None,
         pics=["Isolated converter, three-quarter view", "Converter wired into a harness"]),
    dict(n=12, slug="rs232", title="RS-232 converter", purpose="Basic serial converter, my first board at Virtus",
         layers=2, size=[(31.16, 20.5)], parts="12",
         lede="My first board at Virtus, designed in two days.",
         facts=[],
         bullets=["Converts RS-232 to logic-level serial using a MAX3243.", "Followed straight away by the <a href=\"rs232-isolated.html\">isolated version</a>."],
         extra=None,
         pics=["RS-232 converter, three-quarter view", "Bottom side of the converter"]),
    dict(n=13, slug="transmitter-splitter", title="Transmitter splitter", purpose="Splitter for a radio transmitter module",
         layers=2, size=[(50.2, 55.8)], parts="46",
         lede="A layout revision for a radio transmitter splitter. It was not deployed.",
         facts=[],
         bullets=["I revised the layout, working from a colleague's schematic.", "Signal switching, supply supervision and regulation on two layers."],
         extra=None,
         pics=["Transmitter splitter, three-quarter view", "Transmitter splitter, top view"]),
    dict(n=14, slug="transmitter-adapter", title="Transmitter adapter", purpose="Compact buffer for a radio transmitter module",
         layers=4, size=[(17.0, 20.5)], parts="12",
         lede="A 17 × 21 mm buffer board for a radio transmitter module. It was not deployed.",
         facts=[],
         bullets=["I revised the layout, working from a colleague's schematic.", "Four layers, to route the signals in a very small outline."],
         extra=None,
         pics=["Transmitter adapter beside a coin for scale", "Transmitter adapter, top view"]),
]

# ------------------------------------------------------------------ footer
EDUCATION = "B.S. Electrical Engineering, circuit design specialization<br>University of California, Irvine, 2026"
TOOLS = [
    ("Design", "KiCad, Altium Designer, SolidWorks, Fusion 360"),
    ("Hardware", "Fine-pitch soldering and rework, oscilloscope, logic analyzer, crimping and harnessing, 3D printing"),
    ("Languages", "English and Portuguese (fluent), German and Spanish (conversational)"),
]
