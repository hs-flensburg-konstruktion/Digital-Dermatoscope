# Design Rationale

The requirements for the dermatoscope, the key decisions in the mechanical design and why they were made, and what went wrong on the way. Known weak points are listed in
[known-issues.md](known-issues.md), the team's tasks in the [README](../README.md#team-and-responsibilities).

## Requirements

Based on the course requirements (Konstruktion 3, "Requirements & Specs"), our question list to the client and the first team requirements list (`Docs/development`).
*Type*: must = demand, wish = nice to have (categories from the course requirements). *v5* = status of prototype v5: met, partly met, not met, or open (not tested yet). *Solved in section* = number of the design decision further down in this document that fulfils the requirement (click the number to jump there); – = no separate design decision.

| # | Category | Requirement | Type | Target | v5 | How it is met / what is missing | Solved in section |
|---|---|---|:---:|---|:---:|---|:---:|
| R1 | Ergonomics | One-hand use, good grip for a standard hand | must | – | partly met | Waisted handle with thumb rest; in the user test the device was held by the light tube | [6](#6-battery-in-the-grip-held-by-clamping-ribs) |
| R2 | Ergonomics | Centre of mass in the grip | must | battery inside the grip | met | Battery sits in the handle housing | [6](#6-battery-in-the-grip-held-by-clamping-ribs) |
| R3 | Ergonomics | Low mass | must | ≤ 300 g | met | ≈ 130 g (estimated, prototype not weighed) | – |
| R4 | Ergonomics | No sharp edges at the skin | must | – | met | Chamfered skin side of the light tube | – |
| R5 | Ergonomics | Hand as far away from the examined skin as possible, also for examining animals | must | straight, in-line design | met | No angled head: the light tube and the front of the handle housing lie between the hand and the skin, so the fist – and the examiner – stay further away from the patient or animal | [3](#3-camera-fixed-independently-of-the-xiao-centred) |
| R6 | Function | Fixed distance to the skin | must | constant focus distance | met | Light tube placed flat on the skin | [1](#1-sandwich-construction-with-bayonet) |
| R7 | Function | No stray light, LED does not glare into the camera | must | – | met | Black light tube with saw-tooth light traps, separate LED aperture | [4](#4-led-next-to-the-xiao-with-snap-fingers-and-a-separate-aperture), [5](#5-saw-tooth-light-traps) |
| R8 | Function | Camera precisely on the optical axis | must | centred, reproducible | met | Own camera pocket with hard stop and spring tongue | [3](#3-camera-fixed-independently-of-the-xiao-centred) |
| R9 | Function | Defined skin contact that also shields small skin areas | must | contact Ø ≤ 40 mm | met | The light tube is placed flat on the skin; outer Ø 40 mm at the skin end (parameter `Tubus_Haut_R`) | [1](#1-sandwich-construction-with-bayonet) |
| R10 | Function | Camera on the axis of the device, directly below the handle | must | camera centred | met | You cannot look through the device, so the camera sits on the central axis of the handle and light tube; the examined skin spot is right below the grip and easy to estimate | [3](#3-camera-fixed-independently-of-the-xiao-centred) |
| R11 | Function | Even illumination | must | – | not met | Only one LED; LED ring planned for v2.0 | [4](#4-led-next-to-the-xiao-with-snap-fingers-and-a-separate-aperture) |
| R12 | Energy | Standard, commercially available energy source | must | – | met | 18650 Li-ion pack 3.7 V, 2600 mAh | [6](#6-battery-in-the-grip-held-by-clamping-ribs) |
| R13a | Energy | Runtime for one working day | must | ≥ 2 h switched on (max. use per working day) | met | Calculated ≈ 9–10 h of continuous live streaming (> 15 h switched on without stream); from Seeed data for the XIAO (≈ 155 mA streaming) + firmware (0–80 mA) + LED (10–30 mA) and 1800–2200 mAh usable capacity, see [BOM.md](BOM.md#estimated-battery-runtime). Not measured yet | [6](#6-battery-in-the-grip-held-by-clamping-ribs) |
| R13b | Energy | Runtime for one working week without charging | wish | ≥ 10 h switched on (5 days × 2 h) | partly met | Calculated ≈ 9–10 h (see R13a): just below the target with continuous streaming, reached if the stream is switched off between examinations. Not measured yet | [6](#6-battery-in-the-grip-held-by-clamping-ribs) |
| R14 | Climate | Use in high heat | must | up to 50 °C | met | All parts PETG (softens at ≈ 75–80 °C); not tested in heat | [8](#8-all-parts-in-petg) |
| R15 | Hygiene | Easy to clean and disinfect | must | wipe with alcohol | partly met | Smooth PETG outer surfaces; the light-trap grooves inside the tube are harder to clean, but it is possible because the tube can be removed; not tested; no skin-contact cap | [5](#5-saw-tooth-light-traps), [8](#8-all-parts-in-petg) |
| R16 | Hygiene | Lens protection during transport and when not in use | wish | – | met | Dust cap `01_Dust_Cap` replaces the light tube via the same bayonet, clicks into the end position and closes the optics; printed without supports. Not tested yet, see [known-issues.md](known-issues.md) #9 | [9](#9-mostly-designed-for-fdm-printing) |
| R17 | Maintenance | Simple construction, few parts | must | – | met | 5 printed parts, 8 purchased parts | [1](#1-sandwich-construction-with-bayonet), [10](#10-assembly-without-glue-or-screws) |
| R18 | Maintenance | Disassembly without tools, every part replaceable | must | – | met | Bayonet, locking bar, snap fingers, press fit; battery plugged in | [10](#10-assembly-without-glue-or-screws) |
| R19 | Maintenance | Secure locking of all components | must | – | met | Bayonet with detent, locking bar, clamping ribs | [1](#1-sandwich-construction-with-bayonet), [2](#2-xiao-placed-from-above-held-by-a-locking-bar), [6](#6-battery-in-the-grip-held-by-clamping-ribs) |
| R20 | Manufacturing | FDM-printable with standard settings | must | standard slicer settings (layer height, walls, infill, tree supports), one material | met | One PETG plate 220 × 220 mm, ≈ 3 h 40 min, see [printing.md](printing.md); supports only for the switch bore in the handle housing; the optics plate is support-free since 2026-12-15 (45° roofs in the locking-bar grooves) | [9](#9-mostly-designed-for-fdm-printing) |
| R21 | Manufacturing | Joints without glue and screws | must | – | met | Form and clamping fits only | [10](#10-assembly-without-glue-or-screws) |
| R22 | Manufacturing | Easy to reproduce | must | assembly by a novice with the guide only | partly met | User test passed; fitting the switch is fiddly | [7](#7-push-button-in-the-battery-line) |
| R23 | Manufacturing | Quick assembly | must | ≤ 30 min | open | Not timed yet; the assembly guide estimates approx. 30 min including soldering; in the user test a novice assembled the device with the assembly guide only | [10](#10-assembly-without-glue-or-screws) |
| R24 | Manufacturing | Adaptable to other parts | wish | – | met | Purchased parts such as battery, camera or LED can differ from their nominal dimensions; the parametric model and the customizer script take the builder's measured values and rebuild the parts, see [customizing.md](customizing.md) | – |
| R25 | Robustness | Survives a drop | wish | 2 m | open | Not tested | – |
| R26 | Economy | Low cost | must | < 30 € | not met | ≈ 37 € incl. microSD card, ≈ 32 € without; the largest items are the XIAO (15.40 €) and the battery pack (10.99 €), see [BOM.md](BOM.md) | – |

## 1. Sandwich construction with bayonet
- **Problem:** The optics plate has to sit exactly on the optical axis, and the device has to open for repair and cleaning.
- **Solution:** The light tube locks into the handle housing with a three-lug bayonet and clamps the optics plate between them. At the skin end the tube has an outer diameter of 40 mm: large enough for the camera's field of view, small enough to sit flat on small skin areas and shield them from ambient light.
- **Why:** One hand movement fixes three parts, with no screws and no glue. A ramp with a small detent in the bayonet channels pulls the tube tight and keeps it from turning loose; crush bumps on the tube take up the remaining play.
- **Alternatives considered:** In v2 the light tube and the battery compartment each had their own bayonet on the optics insert. The sandwich saves one of these joints and avoids the play of both adding up. A printed screw thread on the light tube would also be possible, but threads are imprecise on FDM printers.

## 2. XIAO placed from above, held by a locking bar
- **Problem:** In v4 the XIAO had to be slid in sideways, which was hard to assemble.
- **Solution:** The board is placed from above between two side walls with lead-in chamfers and held down by a straight locking bar that slides into grooves in both side walls. The bar is symmetric and engages 2.5 mm on each side.
- **Why:** Snap hooks on the optics plate would be loaded across the print layers, the weakest direction of FDM parts. The bar is loaded in bending along the layers.
- **Alternatives considered:** In v4 the XIAO was slid in sideways into a closed holder. With the camera module attached it was extremely hard to fit, and the camera and SD card were blocked, so this was dropped. The cross bar of v4 also covered the GND, D1 and BAT pads; the bar of v5 leaves them free.

## 3. Camera fixed independently of the XIAO, centred
- **Problem:** The camera defines the optical axis; tolerances of the XIAO mount must not shift the image.
- **Solution:** The camera module sits in its own pocket with a hard stop and a spring tongue, on the centre axis of the light tube.
- **Why:** The image is centred in the light tube, and the camera position does not depend on how the board sits. As you cannot look through the device, the camera on the central axis means the examined skin spot lies directly below the handle, so it is easy to aim. The straight, in-line layout without an angled head also keeps the hand as far as possible from the examined skin, so the examiner also keeps more distance – which matters when animals are examined.
- **Alternatives considered:** In v4 the camera simply lay in a recess and was meant to be pressed down by the XIAO and the locking bar. This never really worked: the camera was not held firmly and vibrated a lot. An off-centre camera opening (x = −3.46 mm, as in the original design) was kept as a variant, but the centred position gives a centred image in the light tube and became the standard.

## 4. LED next to the XIAO with snap fingers and a separate aperture
- **Problem:** Under the XIAO there was no room for the LED, and an aperture moulded into the optics plate would need support structures when printing.
- **Solution:** The LED sits next to the board and is held by three snap fingers over its collar. The aperture is a separate small part pressed into the plate.
- **Why:** As a separate part, the aperture prints without supports, and so does the optics plate (the locking-bar grooves have a 45° roof). The plate underside stays flat as the reference surface for the tube, the LED wires stay short and no glue is needed.
- **Origin:** A first version with three crush ribs in the bore did not hold, most likely because the ribs (0.225 mm) were smaller than one nozzle width and were smoothed away by the slicer. The LED is therefore now held by snap fingers behind its collar, a principle common for 3D-printed LED holders, built parametrically into the optics plate (fingers hook 0.25 mm over the LED collar).
- **Alternatives considered:** In v4 the LED sat under the XIAO, where there was no room for it and its wires. In the first v5 version the LED was meant to be pressed into a bore with crush ribs, which was hardly possible. The snap-finger holder was then designed as a more elegant solution with the help of Claude (AI assistant).

## 5. Saw-tooth light traps
- **Problem:** Light reflecting from the tube wall reduces image contrast.
- **Solution:** Grooves inside the black light tube with a saw-tooth profile.
- **Why:** The steep flank catches stray light; the overhanging flank prints without supports when the tube stands on its skin side.
- **Alternatives considered:** With the light tube of v2 the camera images were washed out and low in contrast, caused by light reflected from the tube wall. Light-trap grooves were added, first with a 45° V-profile (v4), whose upper flank was an overhang that needed supports inside the tube. The saw-tooth profile keeps the light-trapping steep flank and prints without supports.

## 6. Battery in the grip, held by clamping ribs
- **Problem:** A heavy front makes the device tiring to hold.
- **Solution:** The battery sits in the handle and is wired to the push button; behind the button, its own JST-PH plug connects to a socket on the XIAO, so the optics plate with the XIAO can be unplugged from the handle. Flexible ribs, sized for the measured cell diameter, clamp it in the shaft; at the front the sleeve and the ribs are left out over a set length (cable relief), so the protection PCB and the battery wires have room. This length can be set in the Fusion customizer script ("Cable relief length", 20–45 mm, default 33 mm), see [customizing.md](customizing.md).
- **Why:** The weight sits in the hand, and the battery can be pulled out and replaced without tools.
- **Alternatives considered:** The first design had a rectangular battery compartment with four clamping ribs for two AAA cells (see [Hall of Fail](#11-hall-of-fail)). For the round 18650 pack the compartment became a C-shaped sleeve: the slot lets the sleeve spring open, so it clamps the cell with preload and compensates print shrinkage and cell tolerances. The round shape centres the cell, and the sleeve is part of the handle housing, so no lid or separate compartment is needed.

## 7. Push button in the battery line
- **Problem:** The XIAO has no hardware power switch.
- **Solution:** A latching push button sits in series between battery and XIAO. The JST-PH connector sits after the switch and separates the housing side (battery, switch) from the XIAO, so the optics plate can be taken out completely.
- **Why:** The button disconnects the battery completely, so the device is really off and there is no standby drain. It sits on the thumb side and is operated with one hand; the latching action makes the on/off state easy to feel. The waterproof aluminium body with rubber ring has no gaps where dirt can collect, so it is easy to clean.

## 8. All parts in PETG
- **Problem:** The device is meant for use in high heat, and the ESP32-S3 heats up while streaming.
- **Solution:** All parts are printed in PETG.
- **Why:** PLA softens from about 55 °C, PETG only from about 75–80 °C. PETG is also tougher (drop test), withstands alcohol disinfection better, and one material means the whole plate prints in one run.
- **Alternatives considered:** PLA, the usual default material, softens at about 55 °C – too close to the 50 °C target, especially as the XIAO heats up while streaming.

## 9. Mostly designed for FDM printing
- **Problem:** v0 was printed without considering print constraints and did not work.
- **Solution:** 31° internal transitions instead of flat overhangs, lead-in chamfers on the fits, constant wall thickness and print orientations chosen so that loads act along the layers.
- **Why:** The parts print on a standard FDM printer with default settings and fit without reworking. Supports are only needed for the round switch bore in the handle housing. The locking-bar grooves of the optics plate have a 45° roof with only a 0.7 mm flat land at the groove bottom (where the bar is held down), and the XIAO ledges have a 45° chamfer underneath, so the optics plate prints without supports. Details: [printing.md](printing.md).

## 10. Assembly without glue or screws
- **Problem:** Glued or screwed parts are hard to repair and need extra tools and purchased parts.
- **Solution:** Every connection is a clamping or form fit: bayonet for the light tube, locking bar for the XIAO, spring tongue for the camera, snap fingers for the LED, press fit for the aperture, clamping ribs for the battery, nut for the push button.
- **Why:** The device can be taken apart and repaired completely, and the only purchased parts are the electronics.
- **Alternatives considered:** Threaded inserts or glued joints would make the device harder to take apart, need extra tools and purchased parts, and could not be separated for recycling.

## 11. Hall of Fail

What did not work – and what we learned from it.

| What happened | Why | What we changed | Lesson learned |
|---|---|---|---|
| **The wrong power source was ordered first: 2 × AAA batteries** | Two AAA cells give only about 3 V, and even less under load – not enough for the XIAO ESP32S3 Sense, which expects a 3.7 V Li-ion cell at its BAT pads. | One 3.7 V 18650 Li-ion pack with protection PCB, connected to the XIAO BAT pads. | Check the supply requirements of the main board before ordering any parts. |
| **The first version (v0) was completely non-functional** | It was printed without a requirements list and without considering dimensional proportions and printability in general. | Requirements for the mechanical design defined first ([design-process.md](design-process.md)), then designed for FDM: print orientation per part, 31° transitions, lead-in chamfers, tested clearances. | Requirements first, then CAD – and go through the requirements again before starting the design. Design for the manufacturing process from the start, not afterwards. |
| **The camera flex cable was damaged** | The 24-pin FPC was bent and pulled while the camera was fitted and removed several times. | Camera fixed in its own pocket, independent of the XIAO; caution note in assembly step 4; a slightly higher XIAO position is planned for v2.0 ([known-issues.md](known-issues.md) #7). | Do not kink the flex cable, and take more care when fitting and removing the camera. |
| **v4 could not be assembled properly** | The XIAO had to be slid in sideways, a wall next to the camera pocket blocked the camera and the SD card, and the LED sat under the XIAO. | v5: XIAO placed from above and held by a locking bar, wall removed, LED moved next to the XIAO. | Think through the assembly order while designing, not only the finished state. A part that fits in CAD is not automatically a part that can be assembled. |
| **The LED fell out of its bore** | Three crush ribs did not hold the LED reliably in printed PETG. | Three snap fingers hook over the LED collar. | Use a form fit instead of a friction fit where printing tolerances vary. |
| **The locking bar covered the solder pads** | In v4 the cross bar sat right over the GND, D1 and BAT pads of the XIAO, so the battery and LED wires could not be soldered with the XIAO in place. | Bar moved so that the pads stay free. | Model the electronics with their connection points and check in the CAD that every pad stays reachable. |
| **Kept working in the wrong project file** | Changes were made in the v4 file instead of v5, so the printed parts did not match the current design. | Changes transferred to v5, one version declared the standard, files renamed clearly. | One main file, variants only as parameters, clear file names – and check the file name before every change and export. |
| **A pack of JST connectors got lost just before the final build** | The pack with the female JST-PH connectors for the battery went missing right before the maker fair; no spare pack had been ordered. | Last-minute change: the battery leads of the prototype are soldered directly to the XIAO BAT pads. It works, but the battery can no longer be unplugged and can now only be charged via the USB-C port of the XIAO. The documented design keeps the JST-PH connector (male/female, between switch and XIAO). | Order spares of small, cheap parts and keep them in one labelled box. |
