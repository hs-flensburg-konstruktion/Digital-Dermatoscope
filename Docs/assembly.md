# Assembly Guide

Time: approx. 30 min (plus soldering). No glue, no screws: every connection can be undone
for repair or recycling.

> **TODO (Mats):** check every step on the v5 print and add one photo per step
> (`Images/assembly/step_XX.jpg`). The peer-review blind test on 08.12. uses this guide.

![Exploded view: light tube, LED aperture, optics plate, locking bar, handle housing](../Images/renders/dermatoscope_v5_exploded.png)

## Overview

```
skin  ->  [02 Light tube] -- bayonet --> [05 Handle housing]
                 clamps
          [03 Optics plate] with XIAO + camera + LED + [06 LED aperture] + [04 Locking bar]
                                     battery pack in the grip, switch on the thumb side
```

## Step 1 – Prepare the printed parts
Remove brim and strings, test-fit the light tube on the housing (see printing guide).

## Step 2 – LED aperture
Press the **LED aperture (06)** from below into the Ø6.4 mm bore of the **optics plate (03)**.
The rib on the aperture must slide into the guide groove; this fixes its rotation.

## Step 3 – Switch
Push the latching switch from outside through the bore on the thumb side of the **handle
housing (05)** and tighten the nut from inside.

## Step 4 – Wiring
With the switch already in the housing, solder the JST-PH socket (E3) for the battery, the switch
and the LED to the XIAO as shown below. Keep the housing next to the optics plate while soldering
and leave the wires long enough to insert the plate later.

Power comes from the battery pack via the **BAT+ / BAT− solder pads on the underside of the XIAO**,
not via USB-C. The battery itself is not soldered: it is plugged into the JST-PH socket later.
The latching switch sits **in series** between the socket and the XIAO (socket → switch → BAT+).

```
 Battery pack ── plug │ socket E3 (soldered)    XIAO ESP32S3 Sense
 red   (+) ── JST-PH ── switch E4 ──────────── BAT+
 black (−) ── JST-PH ───────────────────────── BAT−

                                     D1 / GPIO2 ── resistor E6 12 Ω ── LED E5 (+)
                                         GND ────────────────────────── LED E5 (−)
```

| Connection | From | To | Wire |
|---|---|---|---|
| Battery + | JST-PH socket E3, red | switch E4, pin 1 | AWG 26 red |
| Switched + | switch E4, pin 2 | XIAO pad BAT+ | AWG 26 red |
| Battery − | JST-PH socket E3, black | XIAO pad BAT− | AWG 26 black |
| LED | XIAO pin D1 (GPIO2) | resistor E6 (12 Ω) → LED anode | AWG 28 |
| LED return | LED cathode | XIAO GND | AWG 28 |

Check the polarity of the socket against the battery plug **before** plugging in the battery:
the pin assignment of JST-PH batteries is not standardised.

## Step 5 – XIAO with camera
**Do not unplug the camera from the XIAO.** Once the XIAO sits in the optics plate, the FPC
connector can no longer be reached, so the camera could not be reconnected.
1. Hold the XIAO with the camera attached and place the camera from above into its pocket in the
   optics plate. The spring tongue (SD-card side) pushes it against the stop on the opposite side;
   four crush ribs centre the lens holder.
2. Lower the XIAO between the two cheeks of the optics plate (the lead-in chamfers guide it).
   The microSD slot must remain accessible.
3. Slide the **locking bar (04)** across the XIAO into the bar slots; it holds the board down.

## Step 6 – LED
Press the LED from above into its Ø5.3 mm bore in the optics plate until its collar sits on the socket.
Three crush ribs clamp the Ø5 mm LED body (0.15 mm interference), so no glue is needed. Route its wires
next to the XIAO.

## Step 7 – Battery
Slide the battery pack into the shaft in the grip, **cable end first, towards the front** (skin side).
The wide front section (Ø23.3 mm over 33 mm, no ribs) takes the bulge of the protection PCB. Behind it,
the shaft is Ø19.5 mm and the flexible ribs leave Ø18.7 mm (printed holes come out slightly smaller), so they clamp the battery. The battery wires
run forward through the 3 mm slot in the sleeve.

## Step 8 – Close the device
1. Plug the JST-PH plug of the battery into the socket soldered to the XIAO.
2. Insert the optics plate into the front of the housing.
3. Put on the **light tube (02)**, align the three lugs with the bayonet channels and turn it until
   it clicks into its end position. The tube clamps the optics plate.

## Disassembly
In reverse order. Turn the light tube back and remove it; everything else comes apart by hand.
