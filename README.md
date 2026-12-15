# Digital Dermatoskop Hochschule Flensburg

**Open-source digital dermatoscope – Team 3, Konstruktion 3**

A fully 3D-printable, repairable handheld **digital dermatoscope** for skin examination,
built around the Seeed Studio **XIAO ESP32S3 Sense** camera board and a single
18650 Li-ion battery pack. The camera image is streamed wirelessly, so the device
can be used for low-cost tele-dermatology.

This repository contains the complete project of Team 3: mechanical design (CAD, print files,
bill of materials, assembly guide, design rationale) and firmware. It was developed in the course
*Konstruktion 3 – Kunststoffkonstruktion* (Prof. Dr.-Ing. Manuel Moritz,
Hochschule Flensburg, winter term 2026/27) as part of an open-source medical
device ecosystem inspired by the [Glia Otoscope](https://github.com/GliaX/Otoscope).

![Digital dermatoscope v5](Images/renders/dermatoscope_v5_hero.png)




---

## How it works

1. **Power:** The 3.7 V / 2600 mAh Li-ion battery pack sits inside the grip. A latching push button on the thumb side switches the battery line to the XIAO ESP32S3 Sense. The battery is charged through the USB-C port of the XIAO.
2. **Light:** A white 5 mm LED, powered by the XIAO, sits next to the camera in the optics plate. A black LED aperture directs its light into the tube.
3. **Distance and stray light:** The black light tube is placed flat on the skin. It keeps the camera at a fixed distance, so the image stays in focus, and blocks ambient light. Saw-tooth grooves inside the tube catch stray reflections.
4. **Image:** The OV3660 camera of the XIAO Sense sits centred on the device axis, directly below the handle, and looks through the tube at the skin.
5. **Live view:** The firmware opens its own Wi-Fi access point. Connect a phone or laptop and open the web page to see the live image and to take photos and videos, which are saved on the microSD card. No app and no internet connection are needed.

Functions and design solutions in detail:

| Function | Solution |
|---|---|
| Hold the device | Waisted, one-hand handle housing with thumb rest; battery in the grip so the centre of mass sits in the hand |
| Keep a defined distance to the skin | Light tube (spacer cone) placed flat on the skin; the camera focus distance is fixed by the tube length |
| Illuminate the skin | One 5 mm LED next to the XIAO, held by three snap fingers over its collar and guided by a press-fit LED aperture |
| Suppress stray light | Saw-tooth light-trap grooves inside the black light tube |
| Capture and transmit the image | XIAO ESP32S3 Sense (camera + Wi-Fi), camera module fixed separately in the optics plate, lens on the device axis |
| Power | 3.7 V / 2600 mAh 18650 pack with protection PCB in the grip, connected to the XIAO BAT pads through a latching push button |
| Assemble / repair without glue | Bayonet light tube clamps the optics plate (sandwich), XIAO held by a locking bar, camera by a spring tongue, LED aperture press-fit |

## Parts overview

| # | Part | File | Material | Print orientation |
|---|---|---|---|---|
| 01 | Dust cap (optional) | `01_Dust_Cap` | PETG | closed floor down |
| 02 | Light tube | `02_Light_Tube` | PETG, black | skin side down |
| 03 | Optics plate | `03_Optics_Plate` | PETG | flat underside down |
| 04 | Locking bar | `04_Locking_Bar` | PETG | flat |
| 05 | Handle housing | `05_Handle_Housing` | PETG, white | standing, rear end down |
| 06 | LED aperture | `06_LED_Aperture` | PETG, black | tube end down |

The numbering follows the CAD files: 00 is the complete assembly (`CAD/STEP/00_Assembly.step`); part 01 is the dust cap, which replaces the light tube for storage and transport (same bayonet).

All parts are printed in **PETG** (heat resistance: the device is meant for use in hot climates and the XIAO heats up while streaming; PLA softens from about 55 °C).

Overall length approx. 173 mm, max. diameter 43.2 mm.

Estimated battery runtime: **about 9–10 h of continuous live streaming** (calculated, not yet measured – see [Docs/BOM.md](Docs/BOM.md#estimated-battery-runtime)).

## Repository structure

```
CAD/
  legacy/      earlier design states (v0 as STL, v2 as STEP)
  Fusion360/   native, fully editable source (Autodesk Fusion archive .f3d)
               + Dermatoscope_customizer/ script to adapt the model to your parts
               + Dermatoscope_v5_customizable.zip (model + script in one download)
  STEP/        neutral exchange format, one file per part + assembly
Printfiles/
  STL/         ready-to-slice meshes (mm)
  3MF/         complete print plate 220 x 220 mm, all parts oriented
Docs/
  BOM.md               bill of materials
  printing.md          3D-print parameters
  assembly.md          step-by-step assembly guide
  design-rationale.md  key design decisions
  known-issues.md      open points and ideas for v2.0
  customizing.md       adapt the CAD to your battery, camera and LED
Images/        renders, photos, design evolution
Firmware/      camera firmware for the XIAO (maintained by Claas, see Docs/Firmware.md)
LICENSE        licence overview
LICENSES/      full licence texts
```

## Quick start

1. Buy the parts in [Docs/BOM.md](Docs/BOM.md) (≈ 37 € incl. microSD card).
2. Download the print files from [Printfiles/](Printfiles) – or the native CAD (Fusion `.f3d`, STEP) from [CAD/](CAD) if you want to change the design.
3. Print the five parts in PETG with the settings in [Docs/printing.md](Docs/printing.md) – or open the ready plate `Printfiles/3MF/Dermatoscope_print_plate_220x220.3mf`.
4. Solder battery, push button and LED following [Docs/soldering instruction.md](Docs/soldering%20instruction.md).
5. Assemble the device following [Docs/assembly.md](Docs/assembly.md) (approx. 30 min including soldering).
6. Flash the firmware following [Docs/Firmware.md](Docs/Firmware.md).

Your battery, camera or LED is slightly different? Enter your measured dimensions in the Fusion script
described in [Docs/customizing.md](Docs/customizing.md) and export new print files.
The script cannot be stored inside the `.f3d` file, so model and script come as one download:
[**Download Dermatoscope_v5_customizable.zip**](CAD/Fusion360/Dermatoscope_v5_customizable.zip?raw=true)
(unzip, open the `.f3d`, then add the `Dermatoscope_customizer` folder via Shift+S → **+ → Add script from folder**).

## Design evolution

| v0 | v2 | v3 | v4 | v5 |
|:---:|:---:|:---:|:---:|:---:|
| <img src="Images/design-evolution/v0_overview.png" height="110"> | <img src="Images/design-evolution/v2_freecad_assembly.png" height="220"> | <img src="Images/design-evolution/v3_fusion_concept.png" height="220"> | <img src="Images/design-evolution/v4_assembly_animation.gif" height="220"> | <img src="Images/renders/dermatoscope_v5_hero.png" height="220"> |
| Original design: separate optics housing, battery compartment and lids | FreeCAD assembly: light tube with internal bayonet, optics insert, closed battery compartment with C-sleeve, locking bar (left: closed, right: section) | First Fusion concept: waisted handle, side switch, light tube bayonet directly in the handle | First printed version; assembly problems (XIAO slid in sideways, camera and SD card blocked) led to v5 | Current state: parametric, XIAO placed from above and held by a locking bar, camera centred, LED snap fingers |
| [`CAD/legacy`](CAD/legacy) (STL) | [`CAD/legacy/v2`](CAD/legacy/v2) (STEP) | – | – | [`CAD`](CAD) |

## User test

A person without any prior knowledge of the device assembled it using only the [assembly guide](Docs/assembly.md)
and then held it as she would use it. The assembly guide was also peer-reviewed in a blind test on 2026-12-08.

| Observation | What it means | Consequence |
|---|---|---|
| The push button needed a little extra explanation during assembly. | Space inside the handle housing is tight; fitting the rubber ring and nut from the inside is the most fiddly step. | Step 2 of the assembly guide explains this in more detail (rubber ring onto the switch beforehand, pull the switch slightly forward to gain room). For v2.0: more room around the switch. |
| She intuitively held the device by the light tube instead of the handle housing. | The intended ergonomics (grip in the waisted handle, battery weight in the hand) are not self-explanatory. | For v2.0: make the grip zone more obvious, e.g. a pronounced thumb rest or grip texture on the handle and a smooth, clearly separated light tube. |
| The push button gets slightly in the way when holding the handle housing. | The fingers rest on the switch, so it can be pressed by accident. | For v2.0: recess the switch or move it to the rear end of the handle. |

## Team and responsibilities

| Person | Role |
|---|---|
| Mats Maacke ([@mama4631](https://github.com/mama4631)) | Mechanical design (CAD, printability, assembly), documentation |
| Claas ([@ClaasDaneke](https://github.com/ClaasDaneke)) | Firmware (Software development, UI-Design)  |
| Henry ([@Henry-2828](https://github.com/Henry-2828)) | Physical wiring and soldering, procurement |
| Santiago ([@SantiagoKempff](https://github.com/SantiagoKempff)) | Mechanical Design (CAD, printability, assembly) |



## Licence

| Content | Licence |
|---|---|
| Hardware design files (`CAD/`, `Printfiles/`) | [CERN-OHL-S-2.0](LICENSES/CERN-OHL-S-2.0.txt) |
| Firmware / software | [MIT](LICENSES/MIT.txt) |
| Documentation and images (`README.md`, `Docs/`, `Images/`) | [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) |

Source location: https://github.com/hs-flensburg-konstruktion/Digital-Dermatoscope – see [LICENSE](LICENSE).
