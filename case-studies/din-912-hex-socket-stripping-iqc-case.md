# Real Cold-Heading QC Case Study: Why an Emergency DIN 912 Backup Lot Failed IQC & Rounded 2.0 mm Hex Sockets

**Maintained by:** [YIXIN FASTENING](https://yixinfastening.com/) (Shenzhen Yixin Hardware Co., Ltd. — In-house M1–M3 cold heading & thread rolling, 3,000 m² Huizhou plant)  
**Full Illustrated Guide (4 Languages):** [English](https://yixinfastening.com/din-912-backup-lot-iqc-rejection-hex-socket-case-study/) · [Deutsch](https://yixinfastening.com/de/din-912-backup-lot-iqc-rejection-hex-socket-case-study/) · [Español](https://yixinfastening.com/es/din-912-backup-lot-iqc-rejection-hex-socket-case-study/) · [日本語](https://yixinfastening.com/ja/din-912-backup-lot-iqc-rejection-hex-socket-case-study/)  
**Machine-Readable IQC Dataset:** [`data/din912_iqc_checklist.csv`](../data/din912_iqc_checklist.csv)

---

## Direct Engineering Takeaway

When an emergency transfer lot of DIN 912-style cylindrical head stainless screws rounded 2.0 mm hex drivers on the assembly line and failed incoming cosmetic inspection on sight, root-cause measurement showed **three cold-heading shortcuts stacked together**:

1. **Oversized hex across-flats (`s`):** `2.05 mm` loose socket instead of controlled `2.00–2.03 mm`
2. **Intentionally shallow hex punch depth (`t`):** `1.90 mm` instead of `1.95–1.98 mm` (a common low-cost shop shortcut used to extend fragile 2.0 mm punch pin life)
3. **Unverified raw stainless wire:** Ordinary stainless stock instead of verified `304HC` cold-heading wire (reference heat `HY1909-5096`, `JIS G4314`, `561 MPa`)

---

## 1. Visual Macro Evidence: Rejected Backup Lot vs. YIXIN Standard Lot

> **Orientation:** Top / Left = Rejected emergency backup transfer lot · Bottom / Right = YIXIN controlled production lot (unretouched macro comparison).

![Real incoming QC macro comparison of rejected DIN 912 backup lot vs. YIXIN standard 304 lot](../assets/case-din912-cosmetic-20261229.webp)

Four visual defects triggered immediate incoming QC rejection before the batch reached assembly:
- **Collapsed top bevel:** Rounded, uneven top chamfer indicating worn heading dies or blank transfer misalignment.
- **Shallow, faint knurling:** Weak cylindrical side knurl ridges instead of crisp, uniform gripping ribs.
- **Dull, uneven end face:** Dark mottled top surface unacceptable on exposed aluminum or optical housings.
- **Internal hex burrs:** Metal flash around the 2.0 mm hex entrance blocking clean, full-depth bit insertion.

---

## 2. Geometry Schematic: Three Cold-Heading Controls That Stopped Stripping

> **Note:** The graphic below is a **Geometry Schematic** for engineering explanation; final dimensions and tolerances follow the confirmed production drawing.

![Geometry schematic showing three cold-heading controls for 2.0 mm hex sockets](../assets/case-din912-tolerance-20261229.webp)

| Check ID | Control Point | Rejected Backup Lot | YIXIN Production Control | Assembly Impact |
| :---: | :--- | :--- | :--- | :--- |
| **IQC-01** | Hex across-flats (`s`) | `2.05 mm` (loose fit) | **`2.00–2.03 mm`** | Cuts radial bit play so torque distributes across all six flats |
| **IQC-02** | Hex socket depth (`t`) | `1.90 mm` (shallow punch) | **`1.95–1.98 mm`** | Preserves full driver wall contact and reduces bit tilt |
| **IQC-03** | Head bevel, knurl & rim | Collapsed bevel, weak knurl, burrs | **Uniform bevel, crisp knurl, burr-free rim** | Passes incoming visual QC directly on exposed assemblies |
| **IQC-04** | Stainless wire grade | Unverified ordinary stainless | **Verified `304HC` wire (`561 MPa`, ref. heat `HY1909-5096`)** | Stable cold-heading flow and stronger socket walls |
| **IQC-05** | Optical screening | Lot sampling only | **Optional 100% optical sorting** (5 in-house systems, order-agreed) | Screens individual cosmetic/dimensional outliers for auto-feeding |

---

## 3. Why Low-Cost Shops Punch Shallow 2.0 mm Hex Sockets

In high-speed cold heading of austenitic stainless steel, the narrow 2.0 mm hexagonal punch pin is the highest-wear consumable in the die set. Pushing `0.05–0.08 mm` deeper increases axial stress and heat on the pin, accelerating chipping and press stops. On low-margin spot orders, some shops deliberately pull punch depth back toward `1.90 mm` and run worn pins until across-flats drift to `2.05 mm` and entrance burrs appear.

Basic caliper inspection of head diameter and overall length will **miss** this combination completely—until operators tilt the hex driver a few degrees and strip the socket wall under normal tightening torque.

---

## 4. Keep DIN 912 Internal Hex or Switch to ISO 14580 Torx?

- **Keep DIN 912 / ISO 4762** if existing counterbores are already sized for cylindrical socket caps and field service requires standard metric hex keys—simply lock across-flats (`s`), minimum socket depth (`t`), and verified `304HC` wire on your drawing.
- **Evaluate ISO 14580 Torx** (`ISO 14580:2011` standard range `M2–M3`; `M1.6` handled separately as custom-to-drawing) on new compact enclosures or automated torque lines where low head height and six-lobe flank load distribution reduce drive cam-out.

---

## Related Engineering Resources & Free 3D CAD

- **DIN 912 Micro Screws + 5 Free 3D STEP/STL Models:** https://yixinfastening.com/din-912-screws/#cad-downloads
- **ISO 14580 Low-Head Torx Screws (M2–M3):** https://yixinfastening.com/iso-14580-torx-screws/
- **Quality Control, 304HC MTC (`HY1909-5096`) & SGS EU-RoHS Proof:** https://yixinfastening.com/quality/#compliance-docs
- **CLI Quick Check:** Run `python tools/micro_screw_lookup.py --iqc-checklist` from the repository root.
