# Assembly Guide

Time: approx. 30 min including soldering. No glue, no screws: every connection can be undone
for repair or recycling.

> Photos show the printed v5 prototype.

![Exploded view: light tube, LED aperture, optics plate, locking bar, handle housing](../Images/renders/dermatoscope_v5_exploded.png)

## Overview

```
skin  ->  [02 Light tube] -- bayonet --> [05 Handle housing]
                 clamps
          [03 Optics plate] with XIAO + camera + LED + [06 LED aperture] + [04 Locking bar]
                                     battery pack in the grip, switch on the thumb side
```

**Before you start:** remove brim and strings from the printed parts and test-fit the light tube on
the housing (see printing guide).

## Step 1 – Battery
Insert the battery pack from the front into the shaft in the grip so that its **cable end points to the
front** (skin side). The wide front section (Ø23.3 mm over 33 mm, no ribs) takes the bulge of the protection
PCB. Behind it, the shaft is Ø19.5 mm and the flexible ribs leave Ø18.3 mm (0.2 mm interference on the
Ø18.5 mm battery), so they clamp the battery. The battery wires run forward through the 3 mm slot in the sleeve.

**Insert the battery before the switch** (step 2): once the switch is mounted, the battery no longer fits
past it.

![Battery in the grip, cable with JST-PH plug towards the front](../Images/assembly/step_01_battery_inserted.jpg)

## Step 2 – Switch
Before mounting, slide the rubber ring over the wires onto the switch body (there is little room inside
the housing later). Push the latching switch from outside through the bore on the thumb side of the
**handle housing (05)** and lead its wires out through the front opening. From inside, place the nut over
the rubber ring and screw both tight. **Tip:** pull the switch slightly forward (towards the front
opening) to get more room while fitting the ring and the nut, then push it back into the bore.

![Pre-wired latching switch with rubber ring](../Images/assembly/step_02_switch.jpg)

![Switch pushed through the bore, wires led out at the front](../Images/assembly/step_02_switch_inserted.jpg)

![Battery and switch wires led out of the front opening](../Images/assembly/step_02_wires_front.jpg)

## Step 3 – Wiring
> **TODO (Henry, [@Henry-2828](https://github.com/Henry-2828)):** document the wiring – photos of the soldered
> connections (BAT pads, switch, LED) and a check of the table below against the real build.

With the switch already in the housing, wire the battery, the switch, the JST-PH connector and the LED
as shown below. Keep the housing next to the optics plate while soldering and leave the wires long
enough to insert the plate later.

![XIAO in the optics plate with the battery and LED wires soldered](../Images/assembly/step_03_wiring.jpg)

> **Note on the photo:** it shows the prototype as built for the maker fair, with the battery leads
> soldered directly to the XIAO, because the female JST-PH connectors had been lost
> (see [Hall of Fail](design-rationale.md#11-hall-of-fail)). The intended build is the one described
> below, with one male/female JST-PH connector between switch and XIAO.

Power comes from the battery pack via the **BAT+ / BAT− solder pads on the underside of the XIAO**,
not via USB-C. The latching switch sits **in series** directly behind the battery (battery + → switch).
The battery's own JST-PH plug (male) is cut off and soldered on again **behind the switch**; the
mating JST-PH socket (female, E3) is soldered to the BAT pads of the XIAO. The two connector halves
are simply plugged into each other, so the optics plate with the XIAO can be unplugged from the
housing completely, while battery and switch stay in the grip.

![Wiring schematic: battery, push button, JST-PH plug behind the button, XIAO, LED](../Images/wiring/wiring_diagram.png)

```
              housing side (stays in the grip)                │  optics plate
 Battery  red (+) ──── switch E4 ──── battery plug (male) │ socket E3 (female) ── XIAO BAT+
 Battery  white/black (−) ─────────── battery plug (male) │ socket E3 (female) ── XIAO BAT−

                                            3V3 ── LED E5 (+, long leg)
                                            GND ── LED E5 (−, short leg)
```

| Connection | From | To | Wire |
|---|---|---|---|
| Battery + | battery lead + (plug cut off) | switch E4, pin 1 | battery lead, extend with E8 red if needed |
| Switched + | switch E4, pin 2 | battery's JST-PH plug (male), + | AWG 26 red (E8) |
| Battery − | battery lead − (plug cut off) | battery's JST-PH plug (male), − | battery lead, extend with E8 white if needed |
| XIAO + | JST-PH socket E3 (female), + | XIAO pad BAT+ | lead of E3 |
| XIAO − | JST-PH socket E3 (female), − | XIAO pad BAT− | lead of E3 |
| LED | XIAO pin 3V3 | LED E5 anode (long leg), no series resistor | E8, same stranded wire |
| LED return | LED E5 cathode (short leg) | XIAO GND | E8, same stranded wire |

1. **Cut the battery plug off one wire at a time** and insulate each cut end straight away: the battery
   is charged, and touching the two leads short-circuits it.
2. Solder battery + to the switch, the switch output and battery − to the plug, and insulate every
   joint with heat-shrink tubing.
3. Check the polarity with a multimeter **before** plugging in: with the switch on, + must be on the
   pin of the plug that mates with the BAT+ wire of socket E3. The pin assignment of JST-PH
   connectors is not standardised, and the wire colours of E3 may not match.

## Step 4 – XIAO with camera
> **Caution:** the camera flex cable (24-pin FPC between the camera module and the expansion board) is very
> sensitive. Do not bend it sharply, fold it or pull on it while unplugging the board and placing the camera;
> hold the camera module and the boards by their edges. A damaged cable means no image
> (see [known issues](known-issues.md), #7).

1. **Unplug the Sense expansion board (with the camera attached) from the XIAO** (board-to-board
   connector). Leave the camera plugged into the expansion board.
2. Place the expansion board from above into the optics plate so that the camera sits in its pocket.
   The spring tongue (SD-card side) pushes the camera against the stop on the opposite side; four crush
   ribs centre the lens holder.

   ![Camera in its pocket, expansion board above it between the cheeks](../Images/assembly/step_04_camera_in_pocket.jpg)
3. Plug the XIAO back onto the expansion board, lowering it between the two cheeks of the optics plate
   (the lead-in chamfers guide it). The microSD slot must remain accessible.

   ![XIAO between the cheeks, USB-C and microSD side visible](../Images/assembly/step_04_xiao_between_cheeks.jpg)
4. Slide the **locking bar (04)** across the XIAO into the bar slots; it holds the board down.

   ![Locking bar (black) across the XIAO, seated in the slots of both cheeks](../Images/assembly/step_04_locking_bar.jpg)

## Step 5 – LED
Press the LED from above into its Ø5.2 mm bore in the optics plate until the three snap fingers click over its
collar and the collar sits on the socket. The hooks overlap the collar by 0.25 mm, so the LED cannot be pushed
out and no glue is needed. Route its wires next to the XIAO.

![LED pressed into its bore next to the XIAO](../Images/assembly/step_05_led_inserted.jpg)

![Top view: XIAO, LED and wires on the optics plate](../Images/assembly/step_05_top_view.jpg)

## Step 6 – LED aperture
Press the **LED aperture (06)** from below into the Ø6.4 mm bore of the **optics plate (03)**.
The rib on the aperture must slide into the guide groove; this fixes its rotation.

![Underside of the optics plate: LED aperture (black) pressed in next to the camera opening](../Images/assembly/step_06_led_aperture.jpg)

## Step 7 – Close the device
1. Plug the JST-PH plug behind the switch into the socket E3 on the XIAO. To take the optics plate
   out later, unplug it there.
2. Insert the optics plate into the front of the housing.
3. Put on the **light tube (02)**, align the three lugs with the bayonet channels and turn it until
   it clicks into its end position. The tube clamps the optics plate.

![View into the light tube from the skin side: camera lens and LED](../Images/assembly/step_07_skin_side_view.jpg)

![Fully assembled dermatoscope, switch on the thumb side](../Images/assembly/step_02_switch_outside.jpg)

## Disassembly
In reverse order. Turn the light tube back and remove it; everything else comes apart by hand.

## Dust cap for storage and transport
When the device is not in use, the **dust cap (01)** replaces the light tube: turn the light tube back and remove it,
put on the dust cap, align its three lugs with the bayonet channels and turn it until it clicks into its end position.
It uses the same bayonet and the same pressure bumps as the light tube, so it also keeps the optics plate clamped
and closes the front completely (camera lens and LED are protected from dust). Store the light tube separately.
