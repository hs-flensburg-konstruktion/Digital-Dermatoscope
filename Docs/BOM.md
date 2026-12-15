# Bill of Materials (BOM)

State: prototype v5, 2026-12-11. Prices are indicative and must be checked.

## 3D-printed parts

All parts are printed in **PETG** (heat resistance, see printing guide).
The real v5 print weighed 70 g in total,

| No. | Part | Qty | Material | CAD volume | Mass (30 % infill) | Files |
|---|---|---|---|---|---|---|
| 01 | Dust cap (optional, replaces the light tube when the device is not in use) | 1 | PETG | 7.95 cm³ | ≈ 10 g | `CAD/STEP/01_Dust_Cap.step`, `Printfiles/STL/01_Dust_Cap.stl` |
| 02 | Light tube | 1 | PETG, black | 14.0 cm³ | ≈ 18 g | `CAD/STEP/02_Light_Tube.step`, `Printfiles/STL/02_Light_Tube.stl` |
| 03 | Optics plate | 1 | PETG | 6.6 cm³ | ≈ 8 g | `CAD/STEP/03_Optics_Plate.step`, `Printfiles/STL/03_Optics_Plate.stl` |
| 04 | Locking bar | 1 | PETG | 0.26 cm³ | ≈ 0.3 g | `CAD/STEP/04_Locking_Bar.step`, `Printfiles/STL/04_Locking_Bar.stl` |
| 05 | Handle housing | 1 | PETG, white | 46.4 cm³ | ≈ 56 g | `CAD/STEP/05_Handle_Housing.step`, `Printfiles/STL/05_Handle_Housing.stl` |
| 06 | LED aperture | 1 | PETG, black | 0.05 cm³ | ≈ 0.1 g | `CAD/STEP/06_LED_Aperture.step`, `Printfiles/STL/06_LED_Aperture.stl` |

All parts together as one print plate: `Printfiles/3MF/Dermatoscope_print_plate_220x220.3mf`.

## Purchased parts

Each position has a description with key data (so an equivalent part can be found) and a link to the part the team actually used. Electronics from reichelt where available; battery, switch and JST connector from Amazon. Prices as of 2026-12-11 (incl. 19 % VAT, without shipping).

| Pos. | Description | Specification | Qty | Source | Price approx. |
|---|---|---|---|---|---|
| E1 | Seeed Studio XIAO ESP32S3 Sense | Seeed part no. 113991115; ESP32-S3, camera module on 24-pin FPC, microSD slot, without pin headers | 1 | [reichelt XIAO ESP32S3 SEN](https://www.reichelt.de/de/de/shop/produkt/xiao_esp32s3_sense_wifi_bt_kamera_ov3660_ohne_header-358353), alternatively [Seeed Studio](https://www.seeedstudio.com/XIAO-ESP32S3-Sense-p-5639.html) | 15.40 € |
| E2 | Li-ion battery pack 18650 (1S1P) | 3.7 V, 2600 mAh, with protection PCB, wires on one end, JST-PH 2.0 2-pin plug, Ø18 × 66 mm nominal (measured Ø18.5 mm incl. wrap), PCB bulge up to Ø21 mm. **Check the plug polarity** before connecting (see assembly guide, step 3) | 1 | [Amazon B0GWQN5B6D (Uxney)](https://www.amazon.de/dp/B0GWQN5B6D) | 10.99 € |
| E3 | JST-PH 2.0 2-pin connector with wires (pigtail), mates with the battery plug | JST PH series, 2.0 mm pitch, with wires; soldered to the BAT pads of the XIAO, the battery is plugged in. Use the half that mates with the battery plug | 1 | [Amazon B07VYR7J49 (GTIWUNG)](https://www.amazon.de/dp/B07VYR7J49) (set) | ≈ 0.10 € per connector |
| E4 | Panel-mount push button, latching, pre-wired | 12 mm thread, head Ø14 mm, max. depth 30 mm, with nut, waterproof, aluminium | 1 | [Amazon B0CLG7C9PF](https://www.amazon.de/dp/B0CLG7C9PF) (pack of 3: 8.99 €) | ≈ 3.00 € |
| E5 | LED 5 mm, white, diffuse | 2500 mcd, 60° beam angle, 20 mA, V<sub>F</sub> max. 3.3 V | 1 | [reichelt 5034W2D-ESA-B](https://www.reichelt.de/de/de/shop/produkt/led_5mm_bedrahtet_weiss_2500_mcd_60_-361641) | 0.13 € |
| E6 | Series resistor for E5 | 12 Ω, carbon film, 1/4 W, 5 %, 0207 (colour bands brown-red-black); LED on D1 / GPIO2 at 3.3 V | 1 | [reichelt 1/4W 12](https://www.reichelt.de/de/de/shop/produkt/widerstand_kohleschicht_12_ohm_0207_250_mw_5_-1345) | 0.12 € |
| E7 | microSD card | for local image storage in the XIAO microSD slot; microSDHC, 4 GB is enough, Class 10, FAT32 (a full-size SD card does not fit) | 1 | [reichelt Intenso microSDHC 4 GB Class 10](https://www.reichelt.de/de/de/shop/produkt/microsdhc-speicherkarte_4gb_intenso_class_10-126585) | 4.95 € |
| E8 | Stranded wire | 0.14 mm² (≈ AWG 26), twin wire red/white | approx. 0.3 m | [reichelt ZL 214RTW-5](https://www.reichelt.de/de/de/shop/produkt/zwillingslitze_0_14_mm_5_m_rot_weiss-23160) (5 m) | 2.35 € |

**Total purchased parts per device: ≈ 37 €** (packs counted pro rata: push button, connector).

No screws, threaded inserts or glue are needed.

## Tools

Soldering iron, side cutter, wire stripper, deburring knife. A caliper helps to check fits but is not required.

## Estimated total mass

Printed parts **70 g measured** (all five parts of the v5 print; estimate ≈ 81 g) + battery ≈ 45–50 g + electronics ≈ 10 g → **≈ 130 g** (requirement: < 300 g). TODO: weigh the assembled prototype.

## Estimated battery runtime

Not measured yet – this is an estimate from the Seeed Studio data and the parts used.

| Load | Current from the battery (3.7 V) | Basis |
|---|---|---|
| XIAO ESP32S3 Sense, Wi-Fi access point + live camera stream | ≈ 155 mA average, peaks ≈ 370 mA | Seeed wiki, "webcam web app" on battery power |
| Extra load of this firmware (Wi-Fi power saving off, `WiFi.setSleep(false)`, saving photos/videos to the microSD card) | + 0 … 80 mA | assumption |
| LED E5 (white, 5 mm) | ≈ 10 … 30 mA | depends on the wiring (directly on 3V3 or via D1 with 12 Ω) and the LED forward voltage |
| **Total** | **≈ 170 … 260 mA, typically ≈ 210 mA** | |

**Usable capacity:** the pack is rated 2600 mAh. The XIAO regulates the battery voltage down to 3.3 V
with a linear regulator, so it stops working once the cell falls to about 3.4–3.5 V; together with
tolerances of a low-cost cell this leaves roughly **1800–2200 mAh** that can really be used.

**Runtime with continuous live streaming: about 7–13 h, typically ≈ 9–10 h.**
With the device switched on but no browser connected, the draw drops to roughly 110–130 mA
(more than 15 h). Switched off, the push button disconnects the battery, so there is no standby drain.

How to measure it on your own build:

1. Fully charge the battery (via the XIAO USB-C port with the switch on, or in an external 18650 charger).
2. Close the device, switch it on, connect a phone to the `Dermatoscope` Wi-Fi and open the live preview.
3. Keep the phone screen on (disable auto-lock) and note the time until the stream stops.

Alternatively, put a multimeter (mA range) in series between the battery socket and the switch
and read the current while streaming: runtime ≈ 0.8 × 2600 mAh / measured current.

Sources: [Seeed wiki – XIAO ESP32S3 power consumption](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/),
camera settings from `Firmware/Firmware_V4`.
