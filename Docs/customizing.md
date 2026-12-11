# Customizing the design to your parts

Batteries, camera modules and LEDs differ slightly between suppliers, and every printer prints holes a little
smaller or larger. The Fusion model is therefore fully parametric, and a small Fusion script,
**Dermatoskop_anpassen** ("adapt dermatoscope"), lets you enter your measured dimensions in a dialog. The
script works out all dependent sizes, rebuilds the model and can export new STEP and STL files.

Files:

| File | Purpose |
|---|---|
| [`CAD/Fusion360/Dermatoskop_v5_customizable.f3d`](../CAD/Fusion360/Dermatoskop_v5_customizable.f3d?raw=true) | Parametric v5 model (camera on the device axis, `Kamera_X` = 0) to open with the script |
| [`CAD/Fusion360/Dermatoskop_anpassen/`](../CAD/Fusion360/Dermatoskop_anpassen) | The Fusion script (`.py` + `.manifest`); keep both files in this folder |
| [`CAD/Fusion360/Dermatoskop_v5_customizable.zip`](../CAD/Fusion360/Dermatoskop_v5_customizable.zip?raw=true) | **Click to download.** Both of the above in one download (plus `HOW_TO_USE.txt`). Fusion cannot store a script inside an `.f3d`, so download this ZIP and unzip it |

## How to use it

1. Open `Dermatoskop_v5_customizable.f3d` in Autodesk Fusion.
2. **Utilities → Add-Ins → Scripts and Add-Ins** (Shift+S), filter *Scripts*. If *Dermatoskop_anpassen*
   is not listed, click **+ → Add script from folder** and choose the `Dermatoskop_anpassen` folder.
3. Run the script. The dialog shows the current values; change only what you have measured.
4. **Apply.** The model rebuilds in 1–2 s. Optionally tick the export boxes to get one STEP per part plus the
   assembly and/or one STL per part (default folder: `Desktop/Dermatoskop_Export_<document>_<date>`).

The document is **not saved** by the script. Undo with Cmd/Ctrl+Z (one step) or close without saving.
The dialog labels are in German; the table below gives the English meaning.

## Inputs (mm)

| Group | Field | Meaning | Allowed range |
|---|---|---|---|
| Battery (18650) | `Akku_D` | Measured battery diameter incl. wrap | 17.5–19.0 |
| | `Akku_L` | Battery length (grip grows with it) | 60–70 |
| | `Akku_Spiel_R` | Radial clearance per side | 0.2–1.0 |
| | Klemm-Zugabe | Clamping allowance for print shrinkage | 0–0.6 |
| | `Akku_Wulst_L` | Length of the free space for the protection-PCB bulge | 20–45 |
| Camera | `Kamera_Modul` | Edge length of the square camera PCB | 7.65–8.5 |
| | `Kamera_Spiel` | Clearance per side | 0.12–0.5 |
| | `Kamera_Bohrung_D` | Lens bore diameter | 6.0–7.6 |
| | `Kamera_X` | Camera axis position (0 = centre) | −1.0–1.0, further limited so spring tongue and stop stay out of the lens bore |
| | `Federzunge_Ueberstand` | Spring-tongue overlap | 0.2–0.65 |
| LED | `LED_D` | Measured LED body diameter | 4.7–5.3 |
| | `LED_Bohrung_Spiel` | Bore clearance between the crush ribs | 0.1–0.4 |
| | `LED_Klemm_Uebermass` | Crush-rib interference | 0–0.25 |
| XIAO board | `XIAO_L`, `XIAO_B`, `XIAO_Platine_Dicke` | Board length, width, thickness | 20.5–21.5, 17.5–18.2, 1.0–1.6 |
| Light tube | `Tubus_Laenge` | Tube length (number of light traps adapts) | 40–60 |

## What the script calculates

- Battery bore = `Akku_D` + 2 × radial clearance
- Rib clamping diameter = `Akku_D` + clamping allowance, rib height = (bore − clamping diameter) / 2
  (example: battery 18.5, clearance 0.5, allowance 0.2 → bore 19.5, clamp 18.7, ribs 0.4 mm)
- Bulge free-space radius = bore / 2 + sleeve wall + 0.05 mm (sleeve fully removed there)
- Camera pocket = module + 2 × clearance; spring-tongue preload = overlap + stop − 2 × clearance
- LED bore = `LED_D` + clearance; crush-rib circle = `LED_D` − interference

## Only valid designs

- Each field has an allowed range (shown in the field label). Outside it, **Apply** is disabled and the reason is
  shown under *Berechnet* (calculated).
- Combination rules: battery bore 18–21 mm, rib height 0.1–0.9 mm, camera pocket 8.25–9.1 mm, spring-tongue
  preload 0.05–0.4 mm, spring tongue and stop must not reach into the lens bore, LED bore 5.0–5.6 mm,
  LED rib circle 4.75–5.3 mm, LED bore clearance + interference ≤ 0.55 mm.
- Safety net: after *Apply* the script checks the timeline, that every part is still one solid body, that no part
  changes its basic shape and that no new overlaps between parts appear. If any check fails, all values are reset
  automatically.
- Tested on 2026-12-09: every limit on its own and 70 random valid combinations rebuilt without errors.

## Why a script and not Fusion configurations?

Fusion *Configurations* store a table of fixed variants (for example "v5" and "camera centred") and are a good way
to ship a few predefined versions. The script is meant for **measured, arbitrary values**: it derives dependent sizes
(bores, rib heights, preload), checks combination rules and resets the model if a rebuild fails, which a
configuration table does not do. Both can be combined: predefined variants as configurations, individual fits via
the script.
