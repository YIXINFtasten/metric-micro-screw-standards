# Free Metric Micro Screw & SEMS 3D CAD Models (`STEP AP214` + `STL` + `OBJ`)

Watertight, 1:1 millimeter-scale 3D CAD reference models maintained by **[YIXIN FASTENING](https://yixinfastening.com/)** (Shenzhen Yixin Hardware Co., Ltd.).

Every model is mathematically verified closed 2-manifold (`0` naked edges, `0` non-manifold edges, positive volume) and supplied in three formats:
- **`.step`** — ISO 10303-21 AP214 (`MANIFOLD_SOLID_BREP`, millimeter SI units) with clean nominal shank for fast CAD assembly import (SolidWorks, Fusion 360, FreeCAD, Creo, Onshape).
- **`.stl`** — High-resolution binary STL with 60° metric thread profile, drive recess geometry, and GitHub interactive 3D preview.
- **`.obj`** — Wavefront OBJ with named bodies (separate screw, spring washer, and flat washer bodies for SEMS).

## Included Models

| Model | Nominal Dimensions (mm) | 3D CAD Files | Spec & OEM Quote Page |
| :--- | :--- | :--- | :--- |
| **DIN 912 / ISO 4762 M2 × 6** Socket Head Cap | `d=2.0`, `P=0.40`, `L=6.0`, `dk=3.8`, `k=2.0`, Hex `s=1.50` (`t=1.10`) | [STEP](yixin-din912-m2x6-socket-cap-micro-screw.step) · [STL (3D View)](yixin-din912-m2x6-socket-cap-micro-screw.stl) · [OBJ](yixin-din912-m2x6-socket-cap-micro-screw.obj) | [DIN 912 Micro Screws](https://yixinfastening.com/din-912-screws/) |
| **ISO 14580 M2 × 5** Torx T6 Cheese Head | `d=2.0`, `P=0.40`, `L=5.0`, `dk=3.8`, `k=1.55`, Torx `T6` (`t=0.72`) | [STEP](yixin-iso14580-m2x5-torx-t6-cheese-head-micro-screw.step) · [STL (3D View)](yixin-iso14580-m2x5-torx-t6-cheese-head-micro-screw.stl) · [OBJ](yixin-iso14580-m2x5-torx-t6-cheese-head-micro-screw.obj) | [ISO 14580 Torx Screws](https://yixinfastening.com/iso-14580-torx-screws/) |
| **SEMS M2.5 × 6** Pan Head + Captive Flat & Spring Washer (`P=3`) | `d=2.5`, `P=0.45`, `L=6.0`, Pan `dk=5.0/k=1.85`, Spring `OD 4.6`, Flat `OD 6.0` | [STEP](yixin-sems-m2-5x6-captive-flat-spring-washer-screw.step) · [STL (3D View)](yixin-sems-m2-5x6-captive-flat-spring-washer-screw.stl) · [OBJ](yixin-sems-m2-5x6-captive-flat-spring-washer-screw.obj) | [SEMS Captive Washer Screws](https://yixinfastening.com/sems-screws/) |
| **Ultra-Thin Wafer Head M1.6 × 4** Low Profile (`0.50 mm` Head, T5) | `d=1.6`, `P=0.35`, `L=4.0`, `dk=4.2`, `k=0.50`, Torx `T5` (`t=0.34`) | [STEP](yixin-wafer-head-m1-6x4-ultra-thin-t5-micro-screw.step) · [STL (3D View)](yixin-wafer-head-m1-6x4-ultra-thin-t5-micro-screw.stl) · [OBJ](yixin-wafer-head-m1-6x4-ultra-thin-t5-micro-screw.obj) | [Wafer Head Micro Screws](https://yixinfastening.com/wafer-head-micro-screws/) |

> **Engineering Notice:** Nominal CAD reference geometry for enclosure clearance and assembly packaging checks. Final production tolerances, thread class, material grade (`304`/`316` stainless, carbon steel, brass), outsourced finish, and optional 100% optical sorting follow the confirmed drawing and quotation.

Licensed under the [MIT License](../LICENSE). Need a custom M1–M3 drawing or M1.6–M6 SEMS stack? Configure your part at https://yixinfastening.com/custom-precision-screws/#configure-custom.

### ISO 14580 reference correction · 2026-12-29

The M2 × 5 model uses a 1.55 mm maximum head height. Retire the earlier 1.30 mm model. The illustrated M1.6 variant is custom, outside [ISO 14580:2011](https://www.iso.org/standard/56456.html). Reference geometry only: simplified drive and thread; confirm the production drawing before use.
