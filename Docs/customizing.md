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
3. Run the script. The dialog asks only for **measured dimensions** and shows the current values; change only what you have measured.
4. **Apply.** The model rebuilds in 1–2 s. Optionally tick the export boxes to get one STEP per part plus the
   assembly and/or one STL per part (default folder: `Desktop/Dermatoskop_Export_<document>_<date>`).

The document is **not saved** by the script. Undo with Cmd/Ctrl+Z (one step) or close without saving.
The dialog labels are in German; the table below gives the English meaning.

## Inputs (mm)

Only measured dimensions are entered. Clearances, clamping and preloads stay at the values of the tested model
(see *What the script calculates*).

| Group | Field | Meaning | Allowed range |
|---|---|---|---|
| Battery (18650) | `Akku_D` | Battery diameter incl. wrap, measured with calipers | 17.5–19.0 |
| | `Akku_L` | Battery length (grip grows with it) | 60–70 |
| | `Akku_Wulst_L` | Cable relief length (dialog: *Freistich Akkukabel*): section from the start of the shaft without sleeve and clamping ribs, where the battery wires exit sideways; the ribs start behind it (default 33) | 20–45 |
| Camera | `Kamera_Modul` | Edge length of the square camera PCB | 7.65–8.5 |
| | `Kamera_Bohrung_D` | Lens bore diameter | 6.0–7.6 |
| LED (5 mm) | `LED_D` | LED body diameter, measured just below the collar | 4.7–5.3 |
| | `LED_Kragen_D` | Collar diameter (rim at the leg end) | 5.5–6.0 |
| | `LED_Kragen_H` | Collar height | 0.6–1.6 |
| XIAO board | `XIAO_L`, `XIAO_B`, `XIAO_Platine_Dicke` | Board length, width, thickness | 20.5–21.5, 17.5–18.2, 1.0–1.6 |
| Light tube | `Tubus_Laenge` | Tube length (number of light traps adapts) | 40–60 |

## What the script calculates

Fixed values from the tested model (not adjustable in the dialog):

- Battery bore = `Akku_D` + 1.0 mm; clamping-rib diameter = `Akku_D` + 0.2 mm (allowance for print shrinkage)
  (example: battery 18.5 → bore 19.5, ribs clamp on 18.7, rib height 0.4 mm)
- Cable relief radius = bore / 2 + sleeve wall + 0.05 mm (sleeve and ribs fully removed there)
- Camera pocket = module + 0.6 mm; spring-tongue preload 0.2 mm; camera on the device axis
- LED bore = `LED_D` + 0.2 mm; the three snap hooks overlap the collar by 0.25 mm (automatically less for a very
  narrow collar, minimum 0.15 mm)

## Only valid designs

- Each field has an allowed range (shown in the field label). Outside it, **Apply** is disabled and the reason is
  shown under *Berechnet* (calculated).
- Combination rules: battery bore 18–21 mm, camera pocket 8.25–9.1 mm, spring tongue and stop must not reach into
  the lens bore, LED bore 5.0–5.6 mm, LED collar at least LED body + 0.5 mm.
- Safety net: after *Apply* the script checks the timeline, that every part is still one solid body, that no part
  changes its basic shape and that no new overlaps between parts appear. If any check fails, all values are reset
  automatically.
- Tested in Fusion on 2026-12-09 (every limit on its own and 70 random valid combinations) and on 2026-12-11
  (LED snap hooks, 48 corner combinations); all rebuilt without errors.

## Why a script and not Fusion configurations?

Fusion *Configurations* store a table of fixed variants (for example "v5" and "camera centred") and are a good way
to ship a few predefined versions. The script is meant for **measured, arbitrary values**: it derives dependent sizes
(bores, rib heights, snap-hook overlap), checks combination rules and resets the model if a rebuild fails, which a
configuration table does not do. Both can be combined: predefined variants as configurations, individual fits via
the script.
