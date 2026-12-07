# Bill of Materials (BOM)

State: prototype v5, 2026-12-07. Prices are indicative and must be checked.

## 3D-printed parts

All parts are printed in **PETG** (heat resistance, see printing guide).

Mass estimated for PETG (1.27 g/cm³) with **30 % infill**, 3 perimeters and 4 top/bottom layers. Most walls are only 2 mm thick, so the perimeters fill them completely; infill only matters in the thicker areas, so the mass is close to a solid part. The real v5 print weighed 70 g in total, about 14 % below the estimate.

| No. | Part | Qty | Material | CAD volume | Mass (30 % infill) | Files |
|---|---|---|---|---|---|---|
| 02 | Light tube | 1 | PETG, black | 14.0 cm³ | ≈ 18 g | `CAD/STEP/02_Light_Tube.step`, `Printfiles/STL/02_Light_Tube.stl` |
| 03 | Optics plate | 1 | PETG | 5.6 cm³ | ≈ 6.5 g | `CAD/STEP/03_Optics_Plate.step`, `Printfiles/STL/03_Optics_Plate.stl` |
| 04 | Locking bar | 1 | PETG | 0.26 cm³ | ≈ 0.3 g | `CAD/STEP/04_Locking_Bar.step`, `Printfiles/STL/04_Locking_Bar.stl` |
| 05 | Handle housing | 1 | PETG, white | 46.4 cm³ | ≈ 56 g | `CAD/STEP/05_Handle_Housing.step`, `Printfiles/STL/05_Handle_Housing.stl` |
| 06 | LED aperture | 1 | PETG, black | 0.05 cm³ | ≈ 0.1 g | `CAD/STEP/06_LED_Aperture.step`, `Printfiles/STL/06_LED_Aperture.stl` |

All parts together as one print plate: `Printfiles/3MF/Dermatoskop_print_plate_220x220.3mf`.

## Purchased parts

Each position has a description with key data (so an equivalent part can be found) and a link to the part the team actually used. Electronics from reichelt where available; battery, switch and JST connector from Amazon. Prices as of 2026-12-05.

| Pos. | Description | Specification | Qty | Source | Price approx. |
|---|---|---|---|---|---|
| E1 | Seeed Studio XIAO ESP32S3 Sense | Seeed part no. 113991115; ESP32-S3, camera module on 24-pin FPC, microSD slot, without pin headers | 1 | [reichelt XIAO ESP32S3 SEN](https://www.reichelt.de/de/de/shop/produkt/xiao_esp32s3_sense_wifi_bt_kamera_ov3660_ohne_header-358353), alternatively [Seeed Studio](https://www.seeedstudio.com/XIAO-ESP32S3-Sense-p-5639.html) | 15.40 € |
| E2 | Li-ion battery pack 18650 (1S1P) | 3.7 V, 2600 mAh, with protection PCB, wires on one end, JST-PH 2.0 2-pin plug, Ø18 × 66 mm nominal (measured Ø18.5 mm incl. wrap), PCB bulge up to Ø21 mm. **Check the plug polarity** before connecting (see assembly guide, step 4) | 1 | [Amazon B0GWQN5B6D (Uxney)](https://www.amazon.de/dp/B0GWQN5B6D) | TODO |
| E3 | JST-PH 2.0 2-pin connector with wires (pigtail), mates with the battery plug | JST PH series, 2.0 mm pitch, with wires; soldered to the BAT pads of the XIAO, the battery is plugged in. Use the half that mates with the battery plug | 1 | [Amazon B07VYR7J49 (GTIWUNG)](https://www.amazon.de/dp/B07VYR7J49) | TODO |
| E4 | Panel-mount push button, latching, pre-wired | 12 mm thread, head Ø14 mm, max. depth 30 mm, with nut, waterproof, aluminium | 1 | [Amazon B0CLG7C9PF](https://www.amazon.de/dp/B0CLG7C9PF) | TODO |
| E5 | LED 5 mm, white, diffuse | 2500 mcd, 60° beam angle, 20 mA, V<sub>F</sub> max. 3.3 V | 1 | [reichelt 5034W2D-ESA-B](https://www.reichelt.de/de/de/shop/produkt/led_5mm_bedrahtet_weiss_2500_mcd_60_-361641) | 0.13 € |
| E6 | Series resistor for E5 | 12 Ω, carbon film, 1/4 W, 5 %, 0207 (colour bands brown-red-black); LED on D1 / GPIO2 at 3.3 V | 1 | reichelt (1/4W 12) | TODO |
| E7 | microSD card | optional, for local image storage; microSDHC 32 GB (FAT32) | 1 | [reichelt SanDisk Ultra 32 GB](https://www.reichelt.de/de/de/shop/produkt/microsdhc-speicherkarte_32gb_sandisk_ultra-297179) | 17.95 € |
| E8 | Stranded wire | 0.14 mm² (≈ AWG 26), twin wire red/white | approx. 0.3 m | [reichelt ZL 214RTW-5](https://www.reichelt.de/de/de/shop/produkt/zwillingslitze_0_14_mm_5_m_rot_weiss-23160) (5 m) | 2.35 € |

No screws, threaded inserts or glue are needed.

## Tools

Soldering iron, side cutter, wire stripper, deburring knife. A caliper helps to check fits but is not required.

## Estimated total mass

Printed parts **70 g measured** (all five parts of the v5 print; estimate ≈ 81 g) + battery ≈ 45–50 g + electronics ≈ 10 g → **≈ 130 g** (requirement: < 300 g). TODO: weigh the assembled prototype.
