#!/usr/bin/env python
import argparse
import copy
import re
from collections import Counter, OrderedDict
from pathlib import Path

import openpyxl


SKILL_DIR = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = SKILL_DIR / "references" / "code-catalog.md"

A321_CEO = {
    "A323", "A324", "A325", "A326", "A327", "A329", "A331", "A332", "A334",
    "A335", "A336", "A338", "A339", "A390", "A392", "A393", "A395", "A396",
    "A397", "A398", "A399", "A601", "A602", "A603", "A604", "A605", "A606",
    "A608", "A609", "A610", "A611", "A612",
}
A321_NEO = {
    "A353", "A356", "A357", "A358", "A501", "A503", "A505", "A506", "A507",
    "A508", "A509", "A510", "A511", "A512", "A613", "A614", "A615", "A616",
    "A617", "A618", "A619", "A620", "A621", "A622", "A623", "A624", "A625",
}
A350_SPECIAL = {"A886", "A887", "A888", "A889"}

COCKPIT_RE = re.compile(
    r"\b(COCKPIT|CKPT|FLT\s?DECK|FLIGHT\s?DECK|PILOT|CAPT|CAPTAIN|F/O|FO\b|"
    r"OBSERVER|CCRC|SUN BLIND ROLLER AT F/O|SLIDING WINDOW)\b"
)
EQUIPMENT_RE = re.compile(
    r"\b(INFANT|UPK|U\.P\.K|F\.?A\.?K|FAK|E\.M\.K|EMK|EXTENSION\s?BELT|"
    r"LIFE\s?VEST|LIFEVEST|LIFFVEST|EMERGENCY|BATTERY|FLASH\s?LIGHT|"
    r"FLASHLIGHT|DEFIBRILLATOR|SPARE|OXYGEN|OXY|SURVIVAL\s?KIT|"
    r"BABY\s?BASSINET|BABY\s?BASINET|SEAT\s*BELT|SECURITY\s+STRAP|SERCURITY\s+STRAP)\b"
)
GENERAL_Y_RE = re.compile(
    r"\b(ALL\s+CABIN|CABIN\s*&\s*IFE|IFE\s+SYSTEM|IFE\s+SYS|IFEC|ICMT|DSU|"
    r"CIDS|PES\s+MUSIC|PRAM\s+AUDIO|IFE\s+NO\s+AUDIO|BOARDING\s+VIDEO|SAFETY\s+VIDEO|SVDU|WIFI|WI-FI|"
    r"BOARDING\s+MUSIC|CARPET|CARPETS|ATTENDANT\s+SEAT|ATTENDANT\s+SEATS|"
    r"ATT\s+SEATS|ATTENDANT\s+SWIVEL\s+SEAT|LAV\b|CABIN|TOILET|SEAT\s+COVER|CEILING\s+PANEL|"
    r"CEILING\s+LIGHT|CURTAIN\s+OF\s+DIVIDER\s+CLASS|BOTTOM\s+COVER\s+OF\s+PAX\s+SEAT)\b"
)


def norm(value):
    return "" if value is None else str(value).strip().upper()


def normalize_header(value):
    return norm(value).replace("Â", "A").replace("Ă", "A").replace("Ê", "E")


def load_catalog(path):
    catalog = OrderedDict()
    if not path or not Path(path).exists():
        return catalog

    for raw_line in Path(path).read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line.startswith("|") or "---" in line:
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 2:
            continue
        if cells[0].upper() in {"PHAN KHOANG", "PHÂN KHOANG"}:
            continue
        zone, code = norm(cells[0]), norm(cells[1])
        if code and zone and code not in catalog:
            catalog[code] = zone
    return catalog


def find_columns(ws):
    headers = {normalize_header(ws.cell(1, c).value): c for c in range(1, ws.max_column + 1)}

    def pick(*names):
        for name in names:
            key = normalize_header(name)
            if key in headers:
                return headers[key]
        return None

    return {
        "ac": pick("AC"),
        "ac_type": pick("AC Type", "AC Type "),
        "work_steps": pick("Work Steps"),
        "description": pick("Description"),
        "code": pick("CODE"),
        "phan_khoang": pick("PHÂN KHOANG", "PHAN KHOANG"),
    }


def seat_map(ac, ac_type, row):
    ac, ac_type = norm(ac), norm(ac_type)
    if "A350" in ac_type or "B787" in ac_type:
        if 1 <= row <= 8:
            return "KHOANG C"
        if 10 <= row <= 15:
            return "KHOANG YD"
        if row >= 16:
            return "KHOANG Y"
    if "A321" in ac_type:
        if ac in A321_CEO:
            return "KHOANG C" if row <= 4 else "KHOANG Y"
        if ac in A321_NEO:
            return "KHOANG C" if row <= 2 else "KHOANG Y"
        return "KHOANG C" if row <= 2 else "KHOANG Y"
    if "A320" in ac_type or "ATR72" in ac_type or ac.startswith("B22") or ac_type in {"#N/A", "N/A", ""}:
        return "KHOANG Y"
    return ""


def explicit_class_zone(text):
    qty = Counter()
    for amount, cls in re.findall(
        r"(\d+)\s*(?:EA|PCS|PAX|SEAT|SEATS)?\s*(Y\s*-?\s*D|YD|C|Y)\s*-?\s*CLASS",
        text,
    ):
        qty[cls.replace(" ", "").replace("-", "")] += int(amount)
    if qty:
        return {"C": "KHOANG C", "YD": "KHOANG YD", "Y": "KHOANG Y"}.get(qty.most_common(1)[0][0], "")
    if re.search(r"\b(Y\s*-?\s*D|YD)\s*-?\s*CLASS\b", text):
        return "KHOANG YD"
    if re.search(r"\b(BUSINESS\s?CLASS|C\s*-?\s*CLASS|C\s?SEAT|C-SEAT)\b", text):
        return "KHOANG C"
    if re.search(r"\b(Y\s*-?\s*CLASS|ECONOMY\s?CLASS|Y-SEAT|Y SEAT)\b", text):
        return "KHOANG Y"
    return ""


def rows_from_text(text):
    rows = []
    context = text

    patterns = [
        r"\b(?:SEAT|SEATS|SEATROW|SEAT\s+ROW|ROW|AT|POSITION)\s*:?\s*((?:\d{1,2}\s*[A-Z]{0,4}\s*[,;/]?\s*)+)",
        r"\b(\d{1,2})\s+(?:SEAT|SEATS|PAX\s+SEAT|PAX\s+SEATS|BOTTOM\s+COVER\s+OF\s+PAX\s+SEAT)\b",
        r"\bPOS\s*:?\s*[A-Z]?\s*0*(\d{1,2})",
        r"\b[CY]\s*0*(\d{1,2})\b",
    ]
    for pattern in patterns:
        for match in re.finditer(pattern, context):
            groups = match.groups()
            source = groups[0]
            for number in re.findall(r"\d{1,2}", source):
                row = int(number)
                if 1 <= row <= 90:
                    rows.append(row)

    seat_like = [
        "SEAT COVER", "MONITOR", "OVERHEAD LOCKER", "OVH DOOR", "LEGREST",
        "TRAYTABLE", "MEAL TABLE", "CEILING LIGHT", "PCU", "SVDU", "SEAT POCKET",
        "HINGE OF OVH", "RECLINE", "BACKREST", "BACKREST CUSHION", "SEATBACK",
        "STOWAGE BIN", "LATCH", "TABLE", "PED", "NO AUDIO",
    ]
    if any(token in context for token in seat_like):
        for match in re.finditer(r"\b(\d{1,2})\s*[A-Z]{1,4}\b", context):
            row = int(match.group(1))
            if 1 <= row <= 90:
                rows.append(row)

    if "OVH" in context or "COMPARTMENT" in context:
        for number in re.findall(r"(?<!\d)(\d{1,2})(?!\d)", context):
            row = int(number)
            if 1 <= row <= 60:
                rows.append(row)
    return rows


def seat_zone(ac, ac_type, text):
    zones = [seat_map(ac, ac_type, row) for row in rows_from_text(text)]
    zones = [zone for zone in zones if zone]
    return Counter(zones).most_common(1)[0][0] if zones else ""


def lav_zone(ac, ac_type, text):
    ac, ac_type = norm(ac), norm(ac_type)
    for lav_no in re.findall(r"\b(?:LAV\s*L?|L)(\d{2})\b", text):
        lav = "L" + lav_no
        if "A321" in ac_type:
            return "KHOANG C" if lav == "L01" or "LAV A" in text else "KHOANG Y"
        if "A350" in ac_type:
            if ac in A350_SPECIAL:
                if lav in {"L11", "L14"}:
                    return "KHOANG C"
                if lav in {"L37", "L38"}:
                    return "KHOANG YD"
                return "KHOANG Y"
            if ac.startswith("A89"):
                if lav in {"L11", "L14"}:
                    return "KHOANG C"
                if lav in {"L35", "L36"}:
                    return "KHOANG YD"
                return "KHOANG Y"
    if re.search(r"\bLAV\s*A\b", text):
        return "KHOANG C" if "A321" in ac_type else "KHOANG Y"
    if "LAV" in text or "TOILET" in text:
        return "KHOANG Y"
    return ""


def galley_zone(ac_type, text):
    ac_type = norm(ac_type)
    match = re.search(r"\bG(?:ALLEY)?\s*#?\s*([1-5])\b|\bG([1-5])\b", text)
    if match:
        g = match.group(1) or match.group(2)
        if g in {"1", "2"}:
            return "KHOANG C"
        if g == "3" and ("A350" in ac_type or "B787" in ac_type):
            return "KHOANG YD"
        if g in {"4", "5"}:
            return "KHOANG Y"
    if re.search(r"\bMID\s+GALLEY\b", text) and ("A350" in ac_type or "B787" in ac_type):
        return "KHOANG YD"
    if re.search(r"\bFWD\s+GALLEY\b", text):
        return "KHOANG C"
    if re.search(r"\bAFT\s+GALLEY\b", text):
        return "KHOANG Y"
    if "GALLEY" in text or re.search(r"\bPOS\s*4A", text):
        return "KHOANG Y"
    return ""


def position_zone(ac_type, text):
    ac_type = norm(ac_type)
    if re.search(r"\bAFT\b", text):
        return "KHOANG Y"
    if re.search(r"\bMID\b", text):
        return "KHOANG YD" if ("A350" in ac_type or "B787" in ac_type) else "KHOANG Y"
    if re.search(r"\bFWD\b", text):
        return "KHOANG C"
    if re.search(r"\bDOOR\s*1|\b1L\b|\b1R\b|\bSIDEWALL\s*1\b", text):
        return "KHOANG C"
    if re.search(r"\bDOOR\s*2|\b2L\b|\b2R\b", text):
        return "KHOANG YD" if ("A350" in ac_type or "B787" in ac_type) else "KHOANG Y"
    if re.search(r"\bDOOR\s*[34]|\b[34][LR]\b", text):
        return "KHOANG Y"
    return ""


def detect_zone(ac, ac_type, work_steps, description):
    text = f"{norm(work_steps)} {norm(description)}"
    if COCKPIT_RE.search(text):
        return "COCKPIT"
    for zone in (explicit_class_zone(text), seat_zone(ac, ac_type, text)):
        if zone:
            return zone
    if EQUIPMENT_RE.search(text):
        return "KHOANG Y"
    for zone in (lav_zone(ac, ac_type, text), galley_zone(ac_type, text), position_zone(ac_type, text)):
        if zone:
            return zone
    if GENERAL_Y_RE.search(text):
        return "KHOANG Y"
    return ""


def copy_style(src, dst):
    if src.has_style:
        dst._style = copy.copy(src._style)
    for attr in ["font", "fill", "border", "alignment", "protection"]:
        setattr(dst, attr, copy.copy(getattr(src, attr)))
    dst.number_format = src.number_format


def process_file(path, catalog, output_dir=None, target_col=13):
    path = Path(path)
    wb = openpyxl.load_workbook(path)
    ws = wb.active
    cols = find_columns(ws)

    phan_col = cols["phan_khoang"]
    if phan_col is None:
        ws.insert_cols(target_col)
        phan_col = target_col
        cols = find_columns(ws)
    ws.cell(1, phan_col).value = "PHÂN KHOANG"

    style_from = max(1, phan_col - 1)
    for row in range(1, ws.max_row + 1):
        copy_style(ws.cell(row, style_from), ws.cell(row, phan_col))
    ws.column_dimensions[openpyxl.utils.get_column_letter(phan_col)].width = max(
        ws.column_dimensions[openpyxl.utils.get_column_letter(style_from)].width or 15,
        15,
    )

    counts = Counter()
    source_counts = Counter()
    non_empty_blank_rows = []

    for row in range(2, ws.max_row + 1):
        code_value = norm(ws.cell(row, cols["code"]).value) if cols["code"] else ""
        zone = ""
        source = "blank"

        if code_value and code_value != "#VALUE!" and code_value in catalog:
            zone = catalog[code_value]
            source = "catalog"
        else:
            zone = detect_zone(
                ws.cell(row, cols["ac"]).value if cols["ac"] else "",
                ws.cell(row, cols["ac_type"]).value if cols["ac_type"] else "",
                ws.cell(row, cols["work_steps"]).value if cols["work_steps"] else "",
                ws.cell(row, cols["description"]).value if cols["description"] else "",
            )
            source = "detect" if zone else "blank"

        ws.cell(row, phan_col).value = zone or None
        counts[zone or None] += 1
        source_counts[source] += 1
        if not zone and any(ws.cell(row, col).value for col in range(1, ws.max_column + 1) if col != phan_col):
            non_empty_blank_rows.append(row)

    if output_dir:
        out_path = Path(output_dir) / path.name
    else:
        out_path = path

    try:
        wb.save(out_path)
    except PermissionError:
        out_path = out_path.with_name(out_path.stem + " - PHAN KHOANG" + out_path.suffix)
        wb.save(out_path)
    finally:
        wb.close()

    return out_path, counts, source_counts, non_empty_blank_rows


def main():
    parser = argparse.ArgumentParser(description="Add/update PHÂN KHOANG column in cabin defect Excel workbooks.")
    parser.add_argument("files", nargs="+", help="Excel .xlsx files to process")
    parser.add_argument("--catalog", default=str(DEFAULT_CATALOG), help="Markdown CODE catalog path")
    parser.add_argument("--output-dir", help="Optional output directory")
    parser.add_argument("--target-col", type=int, default=13, help="Column index for PHÂN KHOANG when inserting")
    args = parser.parse_args()

    catalog = load_catalog(args.catalog)
    if args.output_dir:
        Path(args.output_dir).mkdir(parents=True, exist_ok=True)

    print(f"Loaded catalog codes: {len(catalog)}")
    for file_path in args.files:
        out_path, counts, source_counts, blanks = process_file(
            file_path,
            catalog,
            output_dir=args.output_dir,
            target_col=args.target_col,
        )
        print(f"\n{file_path}")
        print(f"  saved_as: {out_path}")
        print(f"  counts: {dict(counts)}")
        print(f"  sources: {dict(source_counts)}")
        print(f"  non_empty_blank_rows: {len(blanks)}")
        if blanks:
            print(f"  blank_row_samples: {blanks[:20]}")


if __name__ == "__main__":
    main()
