# 3D-Printing Guide

All parts are designed for FDM printing with **as few support structures as possible**. Since 2026-12-15 the optics plate prints without any support (45° roofs in the locking-bar grooves, 45° chamfer under the XIAO ledges), so only the switch bore of the handle housing needs support.

## Virtual print bed

Note: the 3MF plates below still contain the optics plate as of 2026-12-13 (with small supports in the locking-bar grooves) and no dust cap. For the support-free plate, replace it with `Printfiles/STL/03_Optics_Plate.stl` in the slicer and add `01_Dust_Cap.stl` if needed.

All five parts in their print orientation on a 220 × 220 mm bed
(e.g. Prusa MK3/MK4, Bambu A1/P1, Ender 3). The ready-made plate is included as
**`Printfiles/3MF/Dermatoscope_print_plate_220x220.3mf`** and opens directly in the
slicer (PrusaSlicer, Bambu Studio, Cura, OrcaSlicer).

All parts are PETG, so the whole plate prints in one run. If you want the light tube and
LED aperture in black and the housing in white, print in two runs and delete the other
parts in the slicer each time.

## Recommended settings

| Setting | Value |
|---|---|
| Nozzle | 0.4 mm |
| Layer height | 0.2 mm (0.16 mm for optics plate and LED aperture) |
| Perimeters / walls | 3 |
| Top / bottom | 4 / 4 layers |
| Infill | 30 % (all parts; grid or gyroid) |
| Supports | only in the switch bore of the handle housing (horizontal Ø12.2 mm hole); none for the other parts (optics plate support-free since 2026-12-15) |
| Brim | 5 mm for the handle housing (tall, small footprint), none for the others |
| Elephant-foot compensation | 0.15 mm (keeps press fits and the bayonet at nominal size) |

### Tested slicer profile (Bambu Studio)

The plate was sliced in Bambu Studio for a **Bambu Lab H2S** with these settings. The ready-to-print project
including all settings is **`Printfiles/3MF/Dermatoscope_BambuStudio_H2S_PETG.3mf`**.

| Setting | Value |
|---|---|
| Printer / plate | Bambu Lab H2S, 0.4 mm nozzle, Textured PEI plate |
| Filament | Bambu PETG Basic preset (temperatures, cooling and speeds unchanged) |
| Process | "0.20mm Standard @BBL H2S" as base |
| Layer height | 0.20 mm; 0.16 mm per object for the optics plate and LED aperture |
| Walls | 3 |
| Top / bottom | 4 / 4 layers |
| Infill | 30 %, grid |
| Supports | on, tree (auto), threshold angle 30°, not limited to the build plate |
| Brim | handle housing: outer brim 5 mm; other parts: auto |
| Result | ≈ 86 g filament (≈ 2.2 g of it support), ≈ 3 h 50 min for the whole plate (all six parts incl. dust cap) |

## Material

| Part | Material | Reason |
|---|---|---|
| all parts | **PETG** | The device is meant for use in high heat: PETG stays dimensionally stable up to about 75–80 °C, PLA softens from about 55 °C. The XIAO also heats up while streaming. PETG is tougher (drop test) and withstands alcohol disinfection better. |
| Light tube, LED aperture | PETG **black, matte** | absorbs stray light |
| Dust cap (optional) | PETG, any colour | – |
| Handle housing, optics plate, locking bar | PETG, any colour (e.g. white) | – |

PETG guide values: nozzle 230–245 °C, bed 70–85 °C, part cooling fan 30–50 %. On smooth PEI use a
release agent (e.g. glue stick), PETG bonds very strongly to it.

## Orientation

| Part | Orientation | Why |
|---|---|---|
| 01 Dust cap | closed floor down | All walls vertical, the bayonet lugs have the same 45° chamfer as on the light tube, so no support. |
| 02 Light tube | skin side down | The saw-tooth light traps and the 31° internal transition are then self-supporting. |
| 03 Optics plate | flat underside down | The underside is the reference surface for the tube; the XIAO cheeks grow upwards. The locking-bar grooves have a 45° roof (only a 0.7 mm flat land at the groove bottom, where the bar rests) and the XIAO ledges a 45° chamfer underneath, so no support is needed. |
| 04 Locking bar | flat | The bending load acts along the layers. |
| 05 Handle housing | standing, rear end down | Round cross-section without supports; only the round switch bore needs support. |
| 06 LED aperture | tube end down | small round part, roundest when printed standing |

## Post-processing

1. Remove the brim and the supports (switch bore of the housing), and check all edges for strings, especially in the bayonet channels of the housing.
2. Test-fit the light tube before installing the electronics: it must turn into the bayonet and click into its end position.

# 3D-Printing Guide

All parts are designed for FDM printing with **as few support structures as possible**. Since 2026-12-15 the optics plate prints without any support (45° roofs in the locking-bar grooves, 45° chamfer under the XIAO ledges), so only the switch bore of the handle housing needs support.

## Virtual print bed

Note: the 3MF plates below still contain the optics plate as of 2026-12-13 (with small supports in the locking-bar grooves) and no dust cap. For the support-free plate, replace it with `Printfiles/STL/03_Optics_Plate.stl` in the slicer and add `01_Dust_Cap.stl` if needed.

All five parts in their print orientation on a 220 × 220 mm bed
(e.g. Prusa MK3/MK4, Bambu A1/P1, Ender 3). The ready-made plate is included as
**`Printfiles/3MF/Dermatoscope_print_plate_220x220.3mf`** and opens directly in the
slicer (PrusaSlicer, Bambu Studio, Cura, OrcaSlicer).

All parts are PETG, so the whole plate prints in one run. If you want the light tube and
LED aperture in black and the housing in white, print in two runs and delete the other
parts in the slicer each time.

## Recommended settings

| Setting | Value |
|---|---|
| Nozzle | 0.4 mm |
| Layer height | 0.2 mm (0.16 mm for optics plate and LED aperture) |
| Perimeters / walls | 3 |
| Top / bottom | 4 / 4 layers |
| Infill | 30 % (all parts; grid or gyroid) |
| Supports | only in the switch bore of the handle housing (horizontal Ø12.2 mm hole); none for the other parts (optics plate support-free since 2026-12-15) |
| Brim | 5 mm for the handle housing (tall, small footprint), none for the others |
| Elephant-foot compensation | 0.15 mm (keeps press fits and the bayonet at nominal size) |

### Tested slicer profile (Bambu Studio)

The plate was sliced in Bambu Studio for a **Bambu Lab H2S** with these settings. The ready-to-print project
including all settings is **`Printfiles/3MF/Dermatoscope_BambuStudio_H2S_PETG.3mf`**.

| Setting | Value |
|---|---|
| Printer / plate | Bambu Lab H2S, 0.4 mm nozzle, Textured PEI plate |
| Filament | Bambu PETG Basic preset (temperatures, cooling and speeds unchanged) |
| Process | "0.20mm Standard @BBL H2S" as base |
| Layer height | 0.20 mm; 0.16 mm per object for the optics plate and LED aperture |
| Walls | 3 |
| Top / bottom | 4 / 4 layers |
| Infill | 30 %, grid |
| Supports | on, tree (auto), threshold angle 30°, not limited to the build plate |
| Brim | handle housing: outer brim 5 mm; other parts: auto |
| Result | ≈ 78 g filament (≈ 2.4 g of it support), ≈ 26 m, ≈ 3 h 40 min for the whole plate |

## Material

| Part | Material | Reason |
|---|---|---|
| all parts | **PETG** | The device is meant for use in high heat: PETG stays dimensionally stable up to about 75–80 °C, PLA softens from about 55 °C. The XIAO also heats up while streaming. PETG is tougher (drop test) and withstands alcohol disinfection better. |
| Light tube, LED aperture | PETG **black, matte** | absorbs stray light |
| Dust cap (optional) | PETG, any colour | – |
| Handle housing, optics plate, locking bar | PETG, any colour (e.g. white) | – |

PETG guide values: nozzle 230–245 °C, bed 70–85 °C, part cooling fan 30–50 %. On smooth PEI use a
release agent (e.g. glue stick), PETG bonds very strongly to it.

## Orientation

| Part | Orientation | Why |
|---|---|---|
| 01 Dust cap | closed floor down | All walls vertical, the bayonet lugs have the same 45° chamfer as on the light tube, so no support. |
| 02 Light tube | skin side down | The saw-tooth light traps and the 31° internal transition are then self-supporting. |
| 03 Optics plate | flat underside down | The underside is the reference surface for the tube; the XIAO cheeks grow upwards. The locking-bar grooves have a 45° roof (only a 0.7 mm flat land at the groove bottom, where the bar rests) and the XIAO ledges a 45° chamfer underneath, so no support is needed. |
| 04 Locking bar | flat | The bending load acts along the layers. |
| 05 Handle housing | standing, rear end down | Round cross-section without supports; only the round switch bore needs support. |
| 06 LED aperture | tube end down | small round part, roundest when printed standing |

## Post-processing

1. Remove the brim and the supports (switch bore of the housing), and check all edges for strings, especially in the bayonet channels of the housing.
2. Test-fit the light tube before installing the electronics: it must turn into the bayonet and click into its end position.

