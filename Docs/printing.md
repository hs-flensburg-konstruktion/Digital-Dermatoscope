# 3D-Printing Guide

All parts are designed for FDM printing with **as few support structures as possible**.

## Virtual print bed

All five parts in their print orientation on a 220 × 220 mm bed
(e.g. Prusa MK3/MK4, Bambu A1/P1, Ender 3). The ready-made plate is included as
**`Printfiles/3MF/Dermatoskop_print_plate_220x220.3mf`** and opens directly in the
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
| Supports | in the switch bore of the handle housing (horizontal Ø12.2 mm hole) and partly on the optics plate (a few overhangs); none for the other parts |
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
| Handle housing, optics plate, locking bar | PETG, any colour (e.g. white) | – |

PETG guide values: nozzle 230–245 °C, bed 70–85 °C, part cooling fan 30–50 %. On smooth PEI use a
release agent (e.g. glue stick), PETG bonds very strongly to it.

## Orientation

| Part | Orientation | Why |
|---|---|---|
| 02 Light tube | skin side down | The saw-tooth light traps and the 31° internal transition are then self-supporting. |
| 03 Optics plate | flat underside down | The underside is the reference surface for the tube; the XIAO cheeks grow upwards. A few overhangs are printed with support. |
| 04 Locking bar | flat | The bending load acts along the layers. |
| 05 Handle housing | standing, rear end down | Round cross-section without supports; only the round switch bore needs support. |
| 06 LED aperture | tube end down | small round part, roundest when printed standing |

## Post-processing

1. Remove the brim and the supports (switch bore of the housing, overhangs of the optics plate), and check all edges for strings, especially in the bayonet channels of the housing.
2. Test-fit the light tube before installing the electronics: it must turn into the bayonet and click into its end position.
3. Test-fit the LED aperture in its Ø6.4 mm bore; if it is too tight, ream it lightly by hand with a 6.4 mm drill.

## Fits used

| Pairing | Nominal | Clearance |
|---|---|---|
| moving parts (bayonet) | – | 0.35 mm |
| centring fits | – | 0.25 mm |
| XIAO in the optics plate | – | 0.3 mm, lead-in chamfers 0.8 mm |
| LED aperture | pin Ø6.3 in bore Ø6.4 | guided by groove and rib |
| LED (Ø5 mm, collar Ø5.8 × 1 mm) | bore Ø5.2, 3 snap fingers around the collar | hooks overlap the collar by 0.25 mm, 0.1 mm radial and axial clearance |
| battery clamping ribs | Ø18.7 nominal for Ø18.5 cell (measured) | printed holes come out slightly smaller, so the flexible ribs clamp lightly; shaft bore Ø19.5 |
