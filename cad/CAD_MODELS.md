# Free Metric Micro Screw & SEMS 3D CAD Models (`STEP AP214` + `STL` + `OBJ`)

Watertight, 1:1 millimeter-scale 3D CAD reference models covering **all 8 core metric micro-screw & SEMS series**, maintained by **[YIXIN FASTENING](https://yixinfastening.com/)** (Shenzhen Yixin Hardware Co., Ltd.).

Every model is a closed 2-manifold solid (`0` naked edges, `0` non-manifold edges, positive volume) provided for enclosure clearance and CAD assembly packaging checks:
- **`.step`** — ISO 10303-21 AP214 (`MANIFOLD_SOLID_BREP`, millimeter SI units) for SolidWorks, Fusion 360, FreeCAD, Creo, and Onshape.
- **`.stl`** — Binary STL with metric thread profile and drive recess geometry (click any `.stl` file in GitHub for interactive 3D orbit preview).
- **`.obj`** — Wavefront OBJ included on the 4 core hero models (separate bodies for SEMS screw + washers).

Need additional thread diameters and lengths? Download the complete **8-series × 34-size instant CAD library** on `yixinfastening.com`, or grab the packaged ZIP from [GitHub Releases (`v1.1.0`)](https://github.com/YIXINFtasten/metric-micro-screw-standards/releases).

## Included Models (8 Core Series)

| Series & Representative Size | Nominal Reference Dimensions (mm) | 3D CAD Files in `cad/` | Full Size Range & Spec Page |
| :--- | :--- | :--- | :--- |
| **DIN 912 / ISO 4762 M2 × 6** Socket Head Cap | `d=2.0`, `P=0.40`, `L=6.0`, `dk=3.8`, `k=2.0`, Hex `s=1.50` (`t=1.10`) | [STEP](yixin-din912-m2x6-socket-cap-micro-screw.step) · [3D STL](yixin-din912-m2x6-socket-cap-micro-screw.stl) · [OBJ](yixin-din912-m2x6-socket-cap-micro-screw.obj) | [DIN 912 (`M1.4–M3`, 5 sizes)](https://yixinfastening.com/din-912-screws/#cad-downloads) |
| **ISO 14579 M2 × 6** Torx T6 Socket Cap | `d=2.0`, `P=0.40`, `L=6.0`, `dk=3.8`, `k=2.0`, Torx `T6` | [STEP](yixin-iso14579-m2x6-t6.step) · [3D STL](yixin-iso14579-m2x6-t6.stl) | [ISO 14579 (`M2–M3`, 4 sizes)](https://yixinfastening.com/iso-14579-torx-screws/#cad-downloads) |
| **ISO 14580 M2 × 5** Torx T6 Low Cheese Head | `d=2.0`, `P=0.40`, `L=5.0`, `dk=3.8`, `k=1.55` max, Torx `T6` (`t=0.72`) | [STEP](yixin-iso14580-m2x5-torx-t6-cheese-head-micro-screw.step) · [3D STL](yixin-iso14580-m2x5-torx-t6-cheese-head-micro-screw.stl) · [OBJ](yixin-iso14580-m2x5-torx-t6-cheese-head-micro-screw.obj) | [ISO 14580 (`M2–M3`, 4 refs; M1.6 custom)](https://yixinfastening.com/iso-14580-torx-screws/#cad-downloads) |
| **DIN 7984 M2 × 6** Low-Head Socket Cap | `d=2.0`, `P=0.40`, `L=6.0`, `dk=3.8`, `k=1.3`, Hex `s=1.50` | [STEP](yixin-din7984-m2x6.step) · [3D STL](yixin-din7984-m2x6.stl) | [DIN 7984 (`M1.6–M3`, 4 sizes)](https://yixinfastening.com/din-7984-low-head-screws/#cad-downloads) |
| **SEMS M2.5 × 6** Pan Head + Flat & Spring Washer (`P=3`) | `d=2.5`, `P=0.45`, `L=6.0`, Pan `dk=5.0/k=1.85`, Spring `OD 4.6`, Flat `OD 6.0` | [STEP](yixin-sems-m2-5x6-captive-flat-spring-washer-screw.step) · [3D STL](yixin-sems-m2-5x6-captive-flat-spring-washer-screw.stl) · [OBJ](yixin-sems-m2-5x6-captive-flat-spring-washer-screw.obj) | [SEMS `P=3` (`M2–M4`, 4 sizes)](https://yixinfastening.com/sems-screws/#cad-downloads) |
| **Ultra-Thin Wafer Head M1.6 × 4** (`0.50 mm` Head, T5) | `d=1.6`, `P=0.35`, `L=4.0`, `dk=4.2`, `k=0.50`, Torx `T5` (`t=0.34`) | [STEP](yixin-wafer-head-m1-6x4-ultra-thin-t5-micro-screw.step) · [3D STL](yixin-wafer-head-m1-6x4-ultra-thin-t5-micro-screw.stl) · [OBJ](yixin-wafer-head-m1-6x4-ultra-thin-t5-micro-screw.obj) | [Wafer Head (`M1.4–M2.5`, 4 sizes)](https://yixinfastening.com/wafer-head-micro-screws/#cad-downloads) |
| **DIN 7985 / ISO 7045 M2 × 5** Pan Head (`PH0`) | `d=2.0`, `P=0.40`, `L=5.0`, `dk=4.0`, `k=1.6`, Phillips `PH0` | [STEP](yixin-din7985-m2x5-ph0.step) · [3D STL](yixin-din7985-m2x5-ph0.stl) | [Pan Head (`M1.6–M3`, 4 sizes)](https://yixinfastening.com/din-7985-pan-head-micro-screws/#cad-downloads) |
| **DIN 965 / ISO 14581 M2 × 5** 90° Countersunk (`T6`) | `d=2.0`, `P=0.40`, `L=5.0` (incl. head), `dk=3.8`, `k=1.20`, Torx `T6` 90° | [STEP](yixin-iso14581-m2x5-t6.step) · [3D STL](yixin-iso14581-m2x5-t6.stl) | [90° Countersunk (`M1.6–M3`, 4 sizes)](https://yixinfastening.com/din-965-countersunk-micro-screws/#cad-downloads) |

> **Engineering Notice:** Nominal CAD reference geometry for enclosure clearance and assembly packaging checks only. Final production tolerances, thread class, material grade (`304`/`316` stainless, carbon steel, brass), outsourced surface finish, and optional 100% optical sorting follow the confirmed drawing and quotation.

Licensed under the [MIT License](../LICENSE). Need a custom M1–M3 drawing or M1.6–M6 SEMS stack? Configure your part at https://yixinfastening.com/custom-precision-screws/#configure-custom.

### ISO 14580 reference correction · 2026-12-29

The M2 × 5 model uses a 1.55 mm maximum head height. Retire the earlier 1.30 mm model. The illustrated M1.6 variant is custom, outside [ISO 14580:2011](https://www.iso.org/standard/56456.html). Reference geometry only: simplified drive and thread; confirm the production drawing before use.
