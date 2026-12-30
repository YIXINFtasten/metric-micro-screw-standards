#!/usr/bin/env python3
"""Zero-dependency CLI lookup for metric micro screw standards, JIS/DIN/ISO swap risks,
3D CAD reference packs, and the DIN 912 2.0 mm hex socket IQC checklist.

Maintained by YIXIN FASTENING (https://yixinfastening.com/) — MIT License.

Examples:
    python tools/micro_screw_lookup.py --query "ISO 14580"
    python tools/micro_screw_lookup.py --pan-compare M2
    python tools/micro_screw_lookup.py --iqc-checklist
    python tools/micro_screw_lookup.py --list-cad
    python tools/micro_screw_lookup.py --query "DIN 6908" --json
"""
import argparse
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DATASET_PATH = REPO_ROOT / "data" / "standards_dataset.json"


def load_dataset() -> dict:
    if not DATASET_PATH.exists():
        sys.stderr.write(f"Dataset not found: {DATASET_PATH}\n")
        raise SystemExit(1)
    return json.loads(DATASET_PATH.read_text(encoding="utf-8"))


def search_dataset(ds: dict, term: str) -> dict:
    q = term.strip().lower()
    buckets = ds.get("datasets", {})
    out = {}
    for section, rows in buckets.items():
        if not isinstance(rows, list):
            continue
        hits = [r for r in rows if q in json.dumps(r, ensure_ascii=False).lower()]
        if hits:
            out[section] = hits
    return out


def print_table(title: str, rows: list, cols: list) -> None:
    print(f"\n=== {title} ({len(rows)}) ===")
    if not rows:
        print("  (no matches)")
        return
    widths = [max(len(label), max(len(str(r.get(k, ""))) for r in rows)) for k, label in cols]
    header = " | ".join(label.ljust(w) for (_, label), w in zip(cols, widths))
    print(header)
    print("-+-".join("-" * w for w in widths))
    for r in rows:
        print(" | ".join(str(r.get(k, "")).ljust(w) for (k, _), w in zip(cols, widths)))


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Metric Micro Screw & SEMS Standards CLI Lookup (YIXIN FASTENING)"
    )
    ap.add_argument("-q", "--query", help="Search standards, washers, CAD packs, or IQC checks (e.g. 'ISO 14580', 'DIN 6908', 'M2')")
    ap.add_argument("--pan-compare", metavar="SIZE", help="Compare ISO 7045 vs DIN 7985 vs traditional JIS B 1111 (M1.6, M2, M2.5, M3, or ALL)")
    ap.add_argument("--iqc-checklist", action="store_true", help="Show the 5-point DIN 912 2.0 mm hex socket IQC checklist")
    ap.add_argument("--list-cad", action="store_true", help="List all 8 included 1:1 mm 3D CAD reference packs (STEP + STL)")
    ap.add_argument("--json", action="store_true", dest="as_json", help="Emit machine-readable JSON output")
    args = ap.parse_args()

    if not any((args.query, args.pan_compare, args.iqc_checklist, args.list_cad)):
        ap.print_help()
        return

    ds = load_dataset()
    buckets = ds.get("datasets", {})

    if args.pan_compare:
        rows = buckets.get("pan_head_jis_vs_din_iso_m16_m3", [])
        if args.pan_compare.upper() != "ALL":
            rows = [r for r in rows if r.get("nominal_size", "").upper() == args.pan_compare.upper()]
        if args.as_json:
            print(json.dumps(rows, indent=2, ensure_ascii=False))
            return
        print_table(
            "Pan Head Swap Trap: ISO 7045 vs. DIN 7985 vs. JIS B 1111",
            rows,
            [
                ("nominal_size", "Size"),
                ("iso7045_dk_max_mm", "ISO dk"),
                ("iso7045_drive", "ISO Bit"),
                ("din7985_legacy_dk_max_mm", "DIN dk"),
                ("jis_b1111_trad_dk_max_mm", "JIS dk"),
                ("jis_b1111_trad_drive", "JIS Bit"),
                ("swap_risk_level", "Risk"),
            ],
        )
        for r in rows:
            print(f"  * {r['nominal_size']}: {r['key_engineering_note']}")
        return

    if args.iqc_checklist:
        rows = buckets.get("din912_iqc_checklist", [])
        if args.as_json:
            print(json.dumps(rows, indent=2, ensure_ascii=False))
            return
        print_table(
            "DIN 912 2.0 mm Internal Hex Incoming QC (IQC) 5-Point Checklist",
            rows,
            [
                ("check_id", "ID"),
                ("control_point", "Control Point"),
                ("rejected_backup_lot", "Rejected Lot"),
                ("yixin_production_control", "YIXIN Control"),
            ],
        )
        print("\nFull 4-language illustrated case study: https://yixinfastening.com/din-912-backup-lot-iqc-rejection-hex-socket-case-study/")
        return

    if args.list_cad:
        rows = buckets.get("cad_reference_models", [])
        if args.as_json:
            print(json.dumps(rows, indent=2, ensure_ascii=False))
            return
        print_table(
            "Included 1:1 mm Watertight 3D CAD Reference Packs (8 Core Series)",
            rows,
            [
                ("series", "Series"),
                ("size", "Size"),
                ("dk_mm", "dk (mm)"),
                ("k_mm", "k (mm)"),
                ("drive", "Drive"),
                ("step", "STEP File"),
            ],
        )
        print("\nFull 8-series x 34-size download hub: https://yixinfastening.com/products/")
        return

    if args.query:
        hits = search_dataset(ds, args.query)
        if args.as_json:
            print(json.dumps(hits, indent=2, ensure_ascii=False))
            return
        if not hits:
            print(f"No matches for {args.query!r}. Try --list-cad, --iqc-checklist, or --pan-compare ALL.")
            return
        for sec, rows in hits.items():
            print(f"\n[{sec}] ({len(rows)} match{'es' if len(rows) != 1 else ''})")
            for r in rows:
                summary = " | ".join(f"{k}: {v}" for k, v in r.items() if v)
                print(f"  - {summary}")


if __name__ == "__main__":
    main()
