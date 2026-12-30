<p align="center">
  <a href="https://yixinfastening.com/">
    <img src="assets/banner.png" alt="YIXIN FASTENING — Metric Micro Screw & SEMS Standards Reference (M1–M3 / M1.6–M6)" width="100%">
  </a>
</p>

<p align="center">
  <a href="https://yixinfastening.com/"><img src="https://img.shields.io/badge/Website-yixinfastening.com-DF0005?style=flat-square" alt="Website"></a>
  <img src="https://img.shields.io/badge/Micro_Screws-M1_to_M3-141414?style=flat-square" alt="M1 to M3">
  <img src="https://img.shields.io/badge/SEMS_Assembly-M1.6_to_M6-0284C7?style=flat-square" alt="M1.6 to M6 SEMS">
  <img src="https://img.shields.io/badge/3D_CAD-8_Series_STEP_%2B_STL-7C3AED?style=flat-square" alt="8 Series STEP + STL">
  <img src="https://img.shields.io/badge/Docs-EN_%7C_DE_%7C_ES_%7C_JA-0F766E?style=flat-square" alt="EN DE ES JA">
  <a href="https://github.com/YIXINFtasten/metric-micro-screw-standards/releases"><img src="https://img.shields.io/badge/Release-v1.1.0_CAD_Bundle-1E293B?style=flat-square" alt="Release v1.1.0"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-334155?style=flat-square" alt="MIT License"></a>
</p>

# Metric Micro Screw & SEMS Standards Reference + Free 3D CAD (`M1–M3` / `M1.6–M6`)

Open, machine-readable cross-reference tables (`CSV` & `JSON`), a zero-dependency Python CLI lookup tool, real cold-heading QC case studies, and watertight 1:1 mm **3D CAD models (`STEP AP214`, `STL`, `OBJ`)** across **8 core miniature fastener series** for mechanical engineers, CAD designers, and OEM procurement teams working across **DIN**, **ISO**, **JIS**, and **ASME** standards.

> **Engineering Notice:** Reference standard cross-mappings, nominal CAD envelopes, and published dimensions are provided for BOM triage, enclosure clearance checks, and drawing review only. Regional standards (especially traditional `JIS B 1111` vs. ISO-harmonized revisions, legacy `DIN 7985` vs. `ISO 7045`, and `JIS B 1188` vs. `DIN 6900 / ISO 10644`) are **not automatically 1:1 drop-in interchangeable**. Always verify head diameter (`dk`), head height (`k`), cross-recess number, under-head fillet, and tolerances against your controlled engineering drawing.

---

## 1. Free Watertight 3D CAD Models — All 8 Core Series (`STEP AP214` + `STL`)

All 8 representative CAD models in [`cad/`](cad/CAD_MODELS.md) are verified closed 2-manifold solids at 1:1 millimeter scale. Click any **`.stl`** link to spin the interactive 3D model inside GitHub, grab the all-in-one ZIP from [Releases (`v1.1.0`)](https://github.com/YIXINFtasten/metric-micro-screw-standards/releases), or browse the complete **8-series × 34-size instant download library (`M1.4`–`M3` & `M2`–`M4` SEMS)** on `yixinfastening.com`:

| DIN 912 / ISO 4762 M2 × 6 Socket Cap | ISO 14579 M2 × 6 Torx T6 Socket Cap |
| :---: | :---: |
| <a href="cad/yixin-din912-m2x6-socket-cap-micro-screw.stl"><img src="cad/yixin-din912-m2x6-socket-cap-micro-screw_preview.png" alt="M2x6 DIN 912 Socket Head Cap Micro Screw 3D CAD" width="100%"></a> | <a href="cad/yixin-iso14579-m2x6-t6.stl"><img src="cad/yixin-iso14579-m2x6-t6_preview.webp" alt="M2x6 ISO 14579 Torx T6 Socket Cap Micro Screw 3D CAD" width="100%"></a> |
| [STEP](cad/yixin-din912-m2x6-socket-cap-micro-screw.step) · [3D STL](cad/yixin-din912-m2x6-socket-cap-micro-screw.stl) · [OBJ](cad/yixin-din912-m2x6-socket-cap-micro-screw.obj) · [All 5 Sizes](https://yixinfastening.com/din-912-screws/#cad-downloads) | [STEP](cad/yixin-iso14579-m2x6-t6.step) · [3D STL](cad/yixin-iso14579-m2x6-t6.stl) · [All 4 Sizes](https://yixinfastening.com/iso-14579-torx-screws/#cad-downloads) |

| ISO 14580 M2 × 5 Torx T6 Cheese Head (`k=1.55 max`) | DIN 7984 M2 × 6 Low-Head Socket Cap |
| :---: | :---: |
| <a href="cad/yixin-iso14580-m2x5-torx-t6-cheese-head-micro-screw.stl"><img src="cad/yixin-iso14580-m2x5-torx-t6-cheese-head-micro-screw_preview.png" alt="M2x5 ISO 14580 Torx T6 Cheese Head Micro Screw 3D CAD" width="100%"></a> | <a href="cad/yixin-din7984-m2x6.stl"><img src="cad/yixin-din7984-m2x6_preview.webp" alt="M2x6 DIN 7984 Low-Head Socket Cap Micro Screw 3D CAD" width="100%"></a> |
| [STEP](cad/yixin-iso14580-m2x5-torx-t6-cheese-head-micro-screw.step) · [3D STL](cad/yixin-iso14580-m2x5-torx-t6-cheese-head-micro-screw.stl) · [OBJ](cad/yixin-iso14580-m2x5-torx-t6-cheese-head-micro-screw.obj) · [ISO 14580 Specs](https://yixinfastening.com/iso-14580-torx-screws/#cad-downloads) | [STEP](cad/yixin-din7984-m2x6.step) · [3D STL](cad/yixin-din7984-m2x6.stl) · [All 4 Sizes](https://yixinfastening.com/din-7984-low-head-screws/#cad-downloads) |

| SEMS M2.5 × 6 Captive Flat + Spring Washer (`P=3`) | Ultra-Thin Wafer Head M1.6 × 4 (`0.50 mm` Head, T5) |
| :---: | :---: |
| <a href="cad/yixin-sems-m2-5x6-captive-flat-spring-washer-screw.stl"><img src="cad/yixin-sems-m2-5x6-captive-flat-spring-washer-screw_preview.png" alt="M2.5x6 SEMS Captive Flat and Spring Washer Micro Screw 3D CAD" width="100%"></a> | <a href="cad/yixin-wafer-head-m1-6x4-ultra-thin-t5-micro-screw.stl"><img src="cad/yixin-wafer-head-m1-6x4-ultra-thin-t5-micro-screw_preview.png" alt="M1.6x4 Ultra-Thin Wafer Head Torx T5 Micro Screw 3D CAD" width="100%"></a> |
| [STEP](cad/yixin-sems-m2-5x6-captive-flat-spring-washer-screw.step) · [3D STL](cad/yixin-sems-m2-5x6-captive-flat-spring-washer-screw.stl) · [OBJ](cad/yixin-sems-m2-5x6-captive-flat-spring-washer-screw.obj) · [SEMS Spec Builder](https://yixinfastening.com/sems-screws/#configure-sems) | [STEP](cad/yixin-wafer-head-m1-6x4-ultra-thin-t5-micro-screw.step) · [3D STL](cad/yixin-wafer-head-m1-6x4-ultra-thin-t5-micro-screw.stl) · [OBJ](cad/yixin-wafer-head-m1-6x4-ultra-thin-t5-micro-screw.obj) · [All 4 Sizes](https://yixinfastening.com/wafer-head-micro-screws/#cad-downloads) |

| DIN 7985 / ISO 7045 M2 × 5 Pan Head (`PH0`) | DIN 965 / ISO 14581 M2 × 5 90° Countersunk (`T6`) |
| :---: | :---: |
| <a href="cad/yixin-din7985-m2x5-ph0.stl"><img src="cad/yixin-din7985-m2x5-ph0_preview.webp" alt="M2x5 DIN 7985 Pan Head PH0 Micro Screw 3D CAD" width="100%"></a> | <a href="cad/yixin-iso14581-m2x5-t6.stl"><img src="cad/yixin-iso14581-m2x5-t6_preview.webp" alt="M2x5 ISO 14581 90-Degree Countersunk Torx T6 Micro Screw 3D CAD" width="100%"></a> |
| [STEP](cad/yixin-din7985-m2x5-ph0.step) · [3D STL](cad/yixin-din7985-m2x5-ph0.stl) · [All 4 Sizes](https://yixinfastening.com/din-7985-pan-head-micro-screws/#cad-downloads) | [STEP](cad/yixin-iso14581-m2x5-t6.step) · [3D STL](cad/yixin-iso14581-m2x5-t6.stl) · [All 4 Sizes](https://yixinfastening.com/din-965-countersunk-micro-screws/#cad-downloads) |

---

## 2. Real Cold-Heading QC Case Study: DIN 912 Backup Lot IQC Rejection & 2.0 mm Hex Stripping

Read the complete technical breakdown in [`case-studies/din-912-hex-socket-stripping-iqc-case.md`](case-studies/din-912-hex-socket-stripping-iqc-case.md) and the structured 5-check dataset in [`data/din912_iqc_checklist.csv`](data/din912_iqc_checklist.csv).

| Real Macro Comparison (Top/Left: Rejected Backup Lot · Bottom/Right: YIXIN) | Geometry Schematic: 3 Cold-Heading Controls |
| :---: | :---: |
| <a href="case-studies/din-912-hex-socket-stripping-iqc-case.md"><img src="assets/case-din912-cosmetic-20261229.webp" alt="Real macro comparison of rejected DIN 912 backup lot vs. YIXIN standard lot" width="100%"></a> | <a href="case-studies/din-912-hex-socket-stripping-iqc-case.md"><img src="assets/case-din912-tolerance-20261229.webp" alt="Geometry schematic of three cold-heading controls for 2.0 mm hex socket" width="100%"></a> |

- **Three root controls that stopped 2.0 mm hex rounding:** Hex across-flats tightened from `2.05 mm → 2.00–2.03 mm`, socket depth deepened from `1.90 mm (shallow punch) → 1.95–1.98 mm`, and unverified ordinary stainless wire replaced with verified `304HC` wire (`561 MPa`, reference heat `HY1909-5096`, `JIS G4314`).
- **4-Language Illustrated Case Study:** [English](https://yixinfastening.com/din-912-backup-lot-iqc-rejection-hex-socket-case-study/) · [Deutsch](https://yixinfastening.com/de/din-912-backup-lot-iqc-rejection-hex-socket-case-study/) · [Español](https://yixinfastening.com/es/din-912-backup-lot-iqc-rejection-hex-socket-case-study/) · [日本語](https://yixinfastening.com/ja/din-912-backup-lot-iqc-rejection-hex-socket-case-study/)

---

## 3. Quick Zero-Dependency CLI Lookup (`Python 3.8+`)

Query cross-references, pan-head JIS/DIN/ISO swap risks, included CAD files, or the 5-point DIN 912 IQC checklist directly from your terminal (`tools/micro_screw_lookup.py` uses Python's standard library only):

```bash
python tools/micro_screw_lookup.py --query "ISO 14580"
python tools/micro_screw_lookup.py --pan-compare M2
python tools/micro_screw_lookup.py --iqc-checklist
python tools/micro_screw_lookup.py --list-cad
python tools/micro_screw_lookup.py --query "DIN 6908" --json
```

---

## 4. Metric Micro Screw Cross-Reference (DIN ↔ ISO ↔ JIS)

Full dataset: [`data/din_iso_jis_micro_screws_cross_reference.csv`](data/din_iso_jis_micro_screws_cross_reference.csv)

| Family | Primary Standards | Head Profile | Drive System | Typical Micro Size Focus | Engineering Reference & Spec Page |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Socket Head Cap | **DIN 912 / ISO 4762** | Standard cylindrical cap | Internal hex | M1.4–M3 | [DIN 912 Micro Screws](https://yixinfastening.com/din-912-screws/) |
| Low-Head Socket Cap | **DIN 7984** | Compact low cylindrical head | Internal hex | M1.4–M3 | [DIN 7984 Low Head Screws](https://yixinfastening.com/din-7984-low-head-screws/) |
| Torx Socket Head Cap | **ISO 14579** *(DIN EN ISO 14579)* | Standard cylindrical cap | Six-lobe (Torx) | M2–M3 | [ISO 14579 Torx Screws](https://yixinfastening.com/iso-14579-torx-screws/) |
| Torx Low Cheese Head | **ISO 14580** *(DIN EN ISO 14580)* | Low-profile cheese head | Six-lobe (Torx) | M2–M3 | [ISO 14580 Torx Screws](https://yixinfastening.com/iso-14580-torx-screws/) |
| Cross-Recessed Pan Head | **DIN 7985 / ISO 7045 / JIS B 1111** | Rounded pan head | Cross recess (PH / JIS) | M1–M3 | [Pan Head Micro Screws](https://yixinfastening.com/din-7985-pan-head-micro-screws/) |
| Torx Pan Head | **ISO 14583** | Rounded pan head | Six-lobe (Torx) | M1.6–M3 | [DIN 7985 vs. ISO 14583 Guide](https://yixinfastening.com/din-7985-iso-7045-vs-iso-14583-pan-head-micro-screws-guide/) |
| 90° Countersunk Flat Head | **DIN 965 / ISO 7046 / ISO 14581 / ISO 10642** | 90° flat countersunk (L includes head) | PH / Six-lobe Torx / Hex | M1–M3 | [DIN 965 / ISO 14581 Countersunk](https://yixinfastening.com/din-965-countersunk-micro-screws/) |
| Button Head Socket | **ISO 7380-1** (domed) / **ISO 7380-2** (flanged) | Low domed / integral flange | Internal hex | M1.6–M3 | [ISO 7380 Button Head Screws](https://yixinfastening.com/iso-7380-button-head-micro-screws/) |
| Ultra-Thin Wafer Head | Drawing-defined OEM profile | Flat-bottom ultra-thin wafer head | Six-lobe Torx / PH / Hex | M1–M3 | [Ultra-Thin Wafer Head Micro Screws](https://yixinfastening.com/wafer-head-micro-screws/) |
| Thread-Forming (Plastic & Metal) | Wide-spaced plastic / **DIN 7500** trilobular metal | Pan, wafer, countersunk, custom | Six-lobe Torx / PH | M1–M3 | [Plastic vs. Trilobular Metal Guide](https://yixinfastening.com/plastic-vs-trilobular-metal-thread-forming-micro-screws-m1-m3/) |
| SEMS Captive Washer Screws | **DIN 6900 / ISO 10644 / JIS B 1188 / ASME B18.13** | Pan, hex, cheese + captive washer(s) | PH / Torx / Hex | M1.6–M6 | [SEMS Captive Washer Screws](https://yixinfastening.com/sems-screws/) |

---

## 5. Pan Head BOM Swap Trap: Traditional JIS B 1111 vs. DIN 7985 vs. ISO 7045 (M1.6–M3)

Full dataset: [`data/pan_head_jis_b1111_vs_din_7985_iso_7045_m16_m3.csv`](data/pan_head_jis_b1111_vs_din_7985_iso_7045_m16_m3.csv)  
Detailed interactive checker: [JIS B 1111 vs. DIN 7985 / ISO 7045 Interchangeability Guide](https://yixinfastening.com/jis-b-1111-vs-din-7985-iso-7045-pan-head-micro-screws-guide/)

| Nominal Size | Thread Pitch | ISO 7045 (`dk` / `k` / Drive) | Legacy DIN 7985 (`dk` / `k` / Drive) | Traditional JIS B 1111 (`dk` / `k` / Drive) | Key Substitution Risk |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **M1.6** | 0.35 mm | 3.2 mm / 1.3 mm / **PH0** | 3.2 mm / 1.3 mm / **PH0** | 3.2 mm / 1.3 mm / **No. 0** | Closest envelope; confirm recess gauge & under-head fillet |
| **M2** | 0.40 mm | 4.0 mm / 1.6 mm / **PH0** | 4.0 mm / 1.6 mm / **PH0** | **3.5 mm** / 1.3–1.7 mm / **No. 1** | **High:** 0.5 mm head OD jump + `PH0` vs. `No. 1` bit mismatch |
| **M2.5** | 0.45 mm | 5.0 mm / 2.1 mm / **PH1** | 5.0 mm / 2.0 mm / **PH1** | **4.5 mm** / 1.7–2.0 mm / **No. 1** | **Medium–High:** 0.5 mm wider ISO/DIN head can bind in JIS pockets |
| **M3** | 0.50 mm | **5.6 mm** / 2.4 mm / **PH1** | **6.0 mm** / 2.4 mm / **PH1** | **5.5 mm** / 2.0–2.15 mm / **No. 2** | **High:** `PH1` vs. `No. 2` bit mismatch + DIN 7985 6.0 mm OD clash |

---

## 6. SEMS Captive Washer Standards & DIN 6902–6908 Washer Map (M1.6–M6)

Full datasets:
- [`data/sems_standards_din6900_jis_b1188_asme_b1813.csv`](data/sems_standards_din6900_jis_b1188_asme_b1813.csv)
- [`data/sems_captive_washers_din6902_6908.csv`](data/sems_captive_washers_din6902_6908.csv)

Engineering guides:
- [DIN 6900 vs. JIS B 1188 vs. ASME B18.13 SEMS Standards Guide](https://yixinfastening.com/din-6900-jis-b-1188-asme-b18-13-sems-screw-standards-guide/)
- [Flat vs. Conical (DIN 6908) vs. Square Terminal Clamp Washers](https://yixinfastening.com/sems-flat-vs-conical-vs-square-terminal-clamp-washers-guide/)
- [SEMS Anti-Loosening, Galvanic Corrosion & 100% Optical Sorting Guide](https://yixinfastening.com/sems-screw-anti-loosening-galvanic-corrosion-optical-sorting-guide/)

| DIN Captive Washer Spec | Geometry | Primary Engineering Role | Critical Drawing Lock |
| :--- | :--- | :--- | :--- |
| **DIN 6902** | Plain flat captive washer | Load spreading over slots, plastics & coated panels | Washer OD (normal vs. small OD like JIS `P=4`) & thickness |
| **DIN 6904** | Curved spring washer (*Federscheibe*) | Light-load axial take-up in low-torque instruments | Free height vs. compressed height & screw property class |
| **DIN 6905** | Helical split spring lock washer (*Federringe*) | Upper washer in 3-piece spring + flat assemblies (`JIS P=3/P=4`) | Never seat directly on soft aluminum/plastic; stack spring on top of flat |
| **DIN 6907** | External-tooth serrated lock washer (*Fächerscheibe*) | Conductive metal grounding continuity & rotational bite | Confirm paint/oxide breakthrough intent; avoid brittle plastics |
| **DIN 6908** | Conical spring / Belleville washer (*Spannscheibe*) | Compact high-stiffness elastic follow-up across thermal cycling | Specify dome orientation (crown facing screw head) |
| **Square Terminal Plate** | Custom electrical wire-clamping plate | Anti-rotating linear clamping for solid/stranded copper wire | Square width/length, wire-groove/lip orientation & conductive finish |

---

## 7. Multilingual Engineering Portals (`EN` · `DE` · `ES` · `JA`)

Full technical specs, free 3D CAD downloads, and all 37 engineering guides are natively localized across four engineering markets:

| Language | Main Hub | DIN 912 Micro Screws | ISO 14580 Torx | SEMS Assemblies | Technical Guides (37) | Direct RFQ |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **English (EN)** | [Home](https://yixinfastening.com/) | [DIN 912](https://yixinfastening.com/din-912-screws/) | [ISO 14580](https://yixinfastening.com/iso-14580-torx-screws/) | [SEMS](https://yixinfastening.com/sems-screws/) | [Guides](https://yixinfastening.com/technical-guides/) | [Request Quote](https://yixinfastening.com/request-a-quote/) |
| **Deutsch (DE)** | [Startseite](https://yixinfastening.com/de/) | [DIN 912](https://yixinfastening.com/de/din-912-mikroschrauben/) | [ISO 14580](https://yixinfastening.com/de/iso-14580-torx-mikroschrauben/) | [SEMS](https://yixinfastening.com/de/sems-kombischrauben/) | [Ratgeber](https://yixinfastening.com/de/technical-guides/) | [Anfrage](https://yixinfastening.com/de/anfrage/) |
| **Español (ES)** | [Inicio](https://yixinfastening.com/es/) | [DIN 912](https://yixinfastening.com/es/tornillos-din-912/) | [ISO 14580](https://yixinfastening.com/es/tornillos-torx-iso-14580/) | [SEMS](https://yixinfastening.com/es/tornillos-sems/) | [Guías](https://yixinfastening.com/es/technical-guides/) | [Cotización](https://yixinfastening.com/es/cotizacion/) |
| **日本語 (JA)** | [ホーム](https://yixinfastening.com/ja/) | [DIN 912](https://yixinfastening.com/ja/din-912-micro-screws/) | [ISO 14580](https://yixinfastening.com/ja/iso-14580-torx-micro-screws/) | [SEMS](https://yixinfastening.com/ja/sems-washer-screws/) | [技術資料](https://yixinfastening.com/ja/technical-guides/) | [見積り依頼](https://yixinfastening.com/ja/rfq/) |

---

## 8. Repository Map & Machine-Readable Datasets

- `cad/` — 8 watertight 1:1 mm micro screw & SEMS 3D CAD packs (`STEP AP214`, `STL`, previews, plus `OBJ` on core hero packs)
- `case-studies/din-912-hex-socket-stripping-iqc-case.md` — Real cold-heading QC case study with macro comparison & geometry schematic
- `tools/micro_screw_lookup.py` — Zero-dependency Python CLI lookup tool (`--query`, `--pan-compare`, `--iqc-checklist`, `--list-cad`, `--json`)
- `data/din_iso_jis_micro_screws_cross_reference.csv` — Core metric micro screw & SEMS family cross-reference
- `data/pan_head_jis_b1111_vs_din_7985_iso_7045_m16_m3.csv` — M1.6–M3 pan head envelope & driver comparison
- `data/sems_standards_din6900_jis_b1188_asme_b1813.csv` — Regional SEMS screw standards (`DIN 6900`, `DIN 6901`, `JIS B 1188`, `JIS B 1187`, `ASME B18.13`)
- `data/sems_captive_washers_din6902_6908.csv` — Captive washer spec map (`DIN 6902`–`DIN 6908` + square terminal clamp plates)
- `data/din912_iqc_checklist.csv` — Structured 5-point DIN 912 2.0 mm internal hex IQC inspection dataset
- `data/standards_dataset.json` — Combined JSON bundle (`v1.1.0`) for BOM scripts, CAD tooling, and AI documentation indexing

### Additional Open Engineering Resources

- **All 37 Technical Micro-Screw & SEMS Engineering Guides:** https://yixinfastening.com/technical-guides/
- **DIN ↔ ISO Micro Screw Equivalent Lookup:** https://yixinfastening.com/iso-14579-iso-14580-din-equivalent-chart-micro-screws/
- **1-Minute M1–M3 Custom Micro Screw Spec Builder:** https://yixinfastening.com/custom-precision-screws/#configure-custom
- **1-Minute M1.6–M6 SEMS Captive Washer Spec Builder:** https://yixinfastening.com/sems-screws/#configure-sems
- **Robotics & Drone Micro Screws:** https://yixinfastening.com/robotics-drone-micro-screws/
- **Plain-Text AI / LLM Index (`llms.txt`):** https://yixinfastening.com/llms.txt

---

## Maintained By

**[YIXIN FASTENING](https://yixinfastening.com/) (Shenzhen Yixin Hardware Co., Ltd.)** — Founded in 2014 (Longhua, Shenzhen office & Zhenlong Town, Huiyang District, Huizhou 3,000 m² plant, Guangdong, China).
- **In-House Manufacturing:** M1–M3 standard & drawing-defined micro screws (60 precision cold heading + 40 automatic thread rolling machines + 5 automatic optical sorting systems; 50M pcs/month typical output).
- **SEMS Automatic Assembly:** M1.6–M6 captive-washer screw assemblies (distinct from M1–M3 in-house screw forming).
- **Broader Supply Range:** 123 reference fastener SKUs (`SUP-001`–`SUP-123`) in confirmed 304/316 stainless steel, carbon steel and brass, with coordinated outsourced finishes (zinc, nickel, black oxide, passivation, pre-applied nylon thread-locking patch).
- **Regional OEM Procurement Pages:** [USA Micro Screws](https://yixinfastening.com/usa-micro-screws/) · [UK Micro Screws](https://yixinfastening.com/uk-micro-screws/) · [Germany Micro Screws](https://yixinfastening.com/germany-micro-screws/) · [Global Markets](https://yixinfastening.com/markets/)
- **Contact:** `sales@yixinfastening.com` | https://yixinfastening.com/request-a-quote/

Licensed under the [MIT License](LICENSE).

### ISO 14580 reference correction · 2026-12-29

The M2 × 5 model uses a 1.55 mm maximum head height. Retire the earlier 1.30 mm model. The illustrated M1.6 variant is custom, outside [ISO 14580:2011](https://www.iso.org/standard/56456.html). Reference geometry only: simplified drive and thread; confirm the production drawing before use.
