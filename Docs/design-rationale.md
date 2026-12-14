# Design Rationale

The key decisions in the mechanical design and why they were made. Known weak points are listed in
[known-issues.md](known-issues.md), the team's tasks in the [README](../README.md#team-and-responsibilities).

## 1. Sandwich construction with bayonet
- **Problem:** The optics plate has to sit exactly on the optical axis, and the device has to open for repair and cleaning.
- **Solution:** The light tube locks into the handle housing with a three-lug bayonet and clamps the optics plate between them.
- **Why:** One hand movement fixes three parts, with no screws and no glue. A ramp with a small detent in the bayonet channels pulls the tube tight and keeps it from turning loose; crush bumps on the tube take up the remaining play.

## 2. XIAO placed from above, held by a locking bar
- **Problem:** In v4 the XIAO had to be slid in sideways, which was hard to assemble.
- **Solution:** The board is placed from above between two side walls with lead-in chamfers and held down by a straight locking bar that slides into grooves in both side walls. The bar is symmetric and engages 2.5 mm on each side.
- **Why:** Snap hooks on the optics plate would be loaded across the print layers, the weakest direction of FDM parts. The bar is loaded in bending along the layers.

## 3. Camera fixed independently of the XIAO, centred
- **Problem:** The camera defines the optical axis; tolerances of the XIAO mount must not shift the image.
- **Solution:** The camera module sits in its own pocket with a hard stop and a spring tongue, on the centre axis of the light tube.
- **Why:** The image is centred in the light tube, and the camera position does not depend on how the board sits.

## 4. LED next to the XIAO with snap fingers and a separate aperture
- **Problem:** Under the XIAO there was no room for the LED, and an aperture moulded into the optics plate would need support structures when printing.
- **Solution:** The LED sits next to the board and is held by three snap fingers over its collar. The aperture is a separate small part pressed into the plate.
- **Why:** As separate parts, both the optics plate and the aperture print without any support structures. The plate underside stays flat as the reference surface for the tube, the LED wires stay short and no glue is needed.
- **Origin:** A first version with three crush ribs in the bore did not hold, most likely because the ribs (0.225 mm) were smaller than one nozzle width and were smoothed away by the slicer. The LED is therefore now held by snap fingers behind its collar, a principle common for 3D-printed LED holders, built parametrically into the optics plate (fingers hook 0.25 mm over the LED collar).

## 5. Saw-tooth light traps
- **Problem:** Light reflecting from the tube wall reduces image contrast.
- **Solution:** Grooves inside the black light tube with a saw-tooth profile.
- **Why:** The steep flank catches stray light; the overhanging flank prints without supports when the tube stands on its skin side.

## 6. Battery in the grip, held by clamping ribs
- **Problem:** A heavy front makes the device tiring to hold.
- **Solution:** The battery sits in the handle and is plugged into a JST-PH socket on the XIAO. Flexible ribs, sized for the measured cell diameter, clamp it in the shaft; the front of the shaft is widened for the protection PCB.
- **Why:** The weight sits in the hand, and the battery can be pulled out and replaced without tools.

## 7. Push button in the battery line
- **Problem:** The XIAO has no hardware power switch.
- **Solution:** A latching push button sits in series between battery and XIAO.
- **Why:** The device is really off, with no standby drain on the battery.

## 8. All parts in PETG
- **Problem:** The device is meant for use in high heat, and the ESP32-S3 heats up while streaming.
- **Solution:** All parts are printed in PETG.
- **Why:** PLA softens from about 55 °C, PETG only from about 75–80 °C. PETG is also tougher (drop test), withstands alcohol disinfection better, and one material means the whole plate prints in one run.

## 9. Designed for FDM printing
31° internal transitions, lead-in chamfers, a constant wall thickness and print orientations chosen so that loads act along
the layers. Only the round switch bore in the handle housing needs support. Details: [printing.md](printing.md).

## 10. Parametric model with a customising script
- **Problem:** Other builders will not find exactly the same battery, camera or LED.
- **Solution:** The Fusion model is fully parametric, and the script `Dermatoscope_customizer` asks only for measured dimensions and rebuilds the parts with fixed, tested clearances.
- **Why:** The design can be adapted and rebuilt without CAD expertise. See [customizing.md](customizing.md).

## 11. Assembly without glue or screws
- **Problem:** Glued or screwed parts are hard to repair and need extra tools and purchased parts.
- **Solution:** Every connection is a clamping or form fit: bayonet for the light tube, locking bar for the XIAO, spring tongue for the camera, snap fingers for the LED, press fit for the aperture, clamping ribs for the battery, nut for the push button.
- **Why:** The device can be taken apart and repaired completely, and the only purchased parts are the electronics.

## 12. Hall of Fail

What did not work – and what we learned from it.

| What happened | Why | What we changed | Lesson learned |
|---|---|---|---|
| **The wrong power source was ordered first: 2 × AAA batteries** | Two AAA cells give only about 3 V, and even less under load – not enough for the XIAO ESP32S3 Sense, which expects a 3.7 V Li-ion cell at its BAT pads. | One 3.7 V 18650 Li-ion pack with protection PCB, connected to the XIAO BAT pads. | Check the supply requirements of the main board before ordering any parts. |
| **The first version (v0) was completely non-functional** | It was printed without a requirements list and without considering print constraints (orientation, overhangs, clearances). | Requirements for the mechanical design defined first ([design-process.md](design-process.md)), then designed for FDM: print orientation per part, 31° transitions, lead-in chamfers, tested clearances. | Requirements first, then CAD. Design for the manufacturing process from the start, not afterwards. |
| **The camera flex cable was damaged** | The 24-pin FPC was bent and pulled while the camera was fitted and removed several times. | Camera fixed in its own pocket, independent of the XIAO; caution note in assembly step 4; cable channel planned for v2.0 ([known-issues.md](known-issues.md) #8). | Do not kink the flex cable, and take more care when fitting and removing the camera. |
| **v4 could not be assembled properly** | The XIAO had to be slid in sideways, a wall next to the camera pocket blocked the camera and the SD card, and the LED sat under the XIAO. | v5: XIAO placed from above and held by a locking bar, wall removed, LED moved next to the XIAO. | Think through the assembly order while designing, not only the finished state. A part that fits in CAD is not automatically a part that can be assembled. |
| **The LED fell out of its bore** | Three crush ribs did not hold the LED reliably in printed PETG. | Three snap fingers hook over the LED collar. | Use a form fit instead of a friction fit where printing tolerances vary. |
| **The locking bar covered the solder pads** | In v4 the cross bar sat right over the GND, D1 and BAT pads of the XIAO, so the battery and LED wires could not be soldered with the XIAO in place. | Bar moved so that the pads stay free. | Model the electronics with their connection points and check in the CAD that every pad stays reachable. |
| **We kept working in the wrong project file** | Three Fusion files existed side by side (v5, v5 camera centred, v5 customizable). Changes were made in the variant with the off-centre camera opening, although the centred camera had already been chosen as the standard – the printed parts did not match the agreed design. | Changes transferred to all variants, centred camera declared the one standard, files renamed clearly (`Dermatoscope_v5`, `Dermatoscope_v5_customizable`). | One main file, variants only as parameters, clear file names – and check the file name before every change and export. |
| **The JST connectors got lost just before the final build** | The female JST-PH connectors for the battery were small loose parts and went missing right before the maker fair; no spares had been ordered. | Last-minute change: the battery leads of the prototype are soldered directly to the XIAO BAT pads. It works, but the battery can no longer be unplugged for repair. The documented design keeps the JST-PH connector. | Order spares of small, cheap parts and keep them in one labelled box. |
