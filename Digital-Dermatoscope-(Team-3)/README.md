# Digital Dermatoskop Hochschule Flensburg

**Open-source digital dermatoscope – Team 3, Konstruktion 3**

A fully 3D-printable, repairable handheld **digital dermatoscope** for skin examination,
built around the Seeed Studio **XIAO ESP32S3 Sense** camera board and a single
18650 Li-ion battery pack. The camera image is streamed wirelessly, so the device
can be used for low-cost tele-dermatology.

This folder contains the complete project of Team 3: mechanical design (CAD, print files,
bill of materials, assembly guide, design rationale) and firmware. It was developed in the course
*Konstruktion 3 – Kunststoffkonstruktion* (Prof. Dr.-Ing. Manuel Moritz,
Hochschule Flensburg, winter term 2026/27) as part of an open-source medical
device ecosystem inspired by the [Glia Otoscope](https://github.com/GliaX/Otoscope).

![Assembly](Images/renders/assembly_iso.png)

> **Status:** Prototype v5 (CAD state 2026-12-04). Not a medical device. Not
> clinically validated. For education and research only.
>
> **TODO (Mats):** replace the render above with a photo of the final printed prototype.

---

## How it works

| Function | Solution |
|---|---|
| Hold the device | Waisted, one-hand handle housing with thumb rest; battery in the grip so the centre of mass sits in the hand |
| Keep a defined distance to the skin | Light tube (spacer cone) placed flat on the skin; the camera focus distance is fixed by the tube length |
| Illuminate the skin | One 5 mm LED next to the XIAO, guided by a press-fit LED aperture |
| Suppress stray light | Saw-tooth light-trap grooves inside the black light tube |
| Capture and transmit the image | XIAO ESP32S3 Sense (camera + Wi-Fi), camera module fixed separately in the optics plate |
| Power | 3.7 V / 2600 mAh 18650 pack with protection PCB and JST-PH plug; a matching female JST-PH connector is soldered to the XIAO BAT pads, so the battery is simply plugged in; latching push button |
| Assemble / repair without glue | Bayonet light tube clamps the optics plate (sandwich), XIAO held by a locking bar, camera by a spring tongue, LED aperture press-fit |

## Parts overview

| # | Part | File | Material | Print orientation |
|---|---|---|---|---|
| 02 | Light tube | `02_Light_Tube` | PETG, black | skin side down |
| 03 | Optics plate | `03_Optics_Plate` | PETG | flat underside down |
| 04 | Locking bar | `04_Locking_Bar` | PETG | flat |
| 05 | Handle housing | `05_Handle_Housing` | PETG, white | standing, rear end down |
| 06 | LED aperture | `06_LED_Aperture` | PETG, black | tube end down |

All parts are printed in **PETG** (heat resistance: the device is meant for use in hot climates and the XIAO heats up while streaming; PLA softens from about 55 °C).

Overall length approx. 173 mm, max. diameter 43.2 mm.

## Repository structure

```
CAD/
  legacy/      earlier design states (v0, STL)
  Fusion360/   native, fully editable source (Autodesk Fusion archive .f3d)
  STEP/        neutral exchange format, one file per part + assembly
Printfiles/
  STL/         ready-to-slice meshes (mm)
  3MF/         complete print plate 220 x 220 mm, all parts oriented
Docs/
  BOM.md               bill of materials
  printing.md          3D-print parameters
  assembly.md          step-by-step assembly guide
  wiring.md            electrical connections
  design-process.md    design-thinking phases (Empathize -> Implement)
  design-rationale.md  key design decisions
  cad-guide.md         how the CAD model is built and how to modify it
  known-issues.md      open points and ideas for v2.0
  testing.md           user test protocol and results
  ai-usage.md          transparency on AI-assisted design
Images/        renders, photos, design evolution
Firmware/      camera firmware for the XIAO (maintained by Claas, TODO)
LICENSE        licence overview
LICENSES/      full licence texts
```

## Quick start

1. Buy the parts in [Docs/BOM.md](Docs/BOM.md).
2. Print the five parts with the settings in [Docs/printing.md](Docs/printing.md) – or open the ready plate `Printfiles/3MF/Dermatoskop_print_plate_220x220.3mf`.
3. Wire the electronics as in [Docs/wiring.md](Docs/wiring.md).
4. Assemble following [Docs/assembly.md](Docs/assembly.md).
5. Flash the firmware (see *Firmware* below).

To modify the design, start with [Docs/cad-guide.md](Docs/cad-guide.md).

![Print bed](Images/printing/print_bed_iso.png)

## User test

Peer review (blind test of the assembly guide) on 2026-12-08. Protocol: [Docs/testing.md](Docs/testing.md).

**TODO:** results and changes derived from the test.

## Firmware

The firmware is developed by Claas ([@ClaasDaneke](https://github.com/ClaasDaneke)). **TODO (Claas):** link to the firmware folder.

## Team and responsibilities

| Person | Role |
|---|---|
| Mats Maacke | Mechanical design (CAD, printability, assembly, this documentation) |
| Claas ([@ClaasDaneke](https://github.com/ClaasDaneke)) | Firmware – TODO (Claas): describe your tasks |

Each team member adds their own row and tasks.

## Licence

| Content | Licence |
|---|---|
| Hardware design files (`CAD/`, `Printfiles/`) | [CERN-OHL-S-2.0](LICENSES/CERN-OHL-S-2.0.txt) |
| Firmware / software | [MIT](LICENSES/MIT.txt) |
| Documentation and images (`README.md`, `Docs/`, `Images/`) | [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) |

Source location: https://github.com/hs-flensburg-konstruktion/Digital-Dermatoscope (folder `Digital-Dermatoscope-(Team-3)/`) – see [LICENSE](LICENSE).

## Disclaimer

This is a student prototype. It is **not** a certified medical device and must
not be used for diagnosis. Li-ion batteries can be dangerous if damaged or
short-circuited; always use a pack with a protection circuit.
