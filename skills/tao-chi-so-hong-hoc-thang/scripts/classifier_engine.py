from __future__ import annotations

import json
import re
import shutil
import sys
from collections import Counter
from copy import copy
from pathlib import Path
from typing import Any

from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter


APP_NAME = "PhanLoaiKpnFindingCab"


def app_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def bundled_config_path() -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS) / "rules_config.json"
    return Path(__file__).resolve().parent / "rules_config.json"


def user_config_path() -> Path:
    return app_dir() / "rules_config.json"


def ensure_user_config() -> Path:
    target = user_config_path()
    if not target.exists():
        shutil.copy2(bundled_config_path(), target)
    return target


def load_config(path: str | Path | None = None) -> dict[str, Any]:
    config_path = Path(path) if path else ensure_user_config()
    with config_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_config(config: dict[str, Any], path: str | Path | None = None) -> Path:
    config_path = Path(path) if path else ensure_user_config()
    with config_path.open("w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)
        f.write("\n")
    return config_path


def clean_text(value: object) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value).replace("\u200e", " ")).strip()


def normalize_header(value: object) -> str:
    return clean_text(value)


POSITION_PATTERNS = [
    re.compile(r"\bSEAT\s*ROW\s*0*([1-9]\d{0,2})\s*[A-K]*\b", re.IGNORECASE),
    re.compile(r"\bSEAT\s+BACK\s*0*([1-9]\d{0,2})\s*[A-K]*\b", re.IGNORECASE),
    re.compile(r"\bSEAT\s*0*([1-9]\d{0,2})\s*[A-K]{1,6}\b", re.IGNORECASE),
    re.compile(r"\bROW\s*0*([1-9]\d{0,2})\s*[A-K]*\b", re.IGNORECASE),
    re.compile(r"\bPOS\s*Y?\s*0*([1-9]\d{0,2})\s*[A-K]*\b", re.IGNORECASE),
    re.compile(r"\bOVERHEAD\s+LOCKER\s*0*([1-9]\d{0,2})\s*[A-K]*\b", re.IGNORECASE),
    re.compile(r"(?<![-A-Z0-9])0*([1-9]\d{0,2})(?!EA\b)[A-K]{1,6}\b(?!-)", re.IGNORECASE),
]


CLASSIFICATION_COLUMNS = [
    "Tổ đề xuất",
    "REF (TAG NAME)",
    "Nhóm hỏng hóc",
    "Rule ID",
    "Keyword khớp",
    "Độ tin cậy",
    "Tổ trưởng",
    "MP phụ trách",
    "Hàng ghế nhận diện",
    "Khoang nhận diện",
]


def source_headers(ws) -> list[str]:
    return [normalize_header(cell.value) for cell in ws[1]]


def row_has_business_text(record: dict[str, object]) -> bool:
    key_text = " ".join(
        clean_text(record.get(col))
        for col in ["Wo No", "ADD Code", "Info", "Work Steps", "Description"]
    ).strip()
    return bool(key_text)


def classify_text(record: dict[str, object]) -> str:
    return " ".join(
        clean_text(record.get(col))
        for col in ["ADD Code", "Info", "Work Steps", "Description"]
    ).upper()


def detect_seat_rows(text: str) -> list[tuple[int, str]]:
    rows: list[tuple[int, str]] = []
    seen: set[tuple[int, str]] = set()
    for pattern in POSITION_PATTERNS:
        for match in pattern.finditer(text):
            row_no = int(match.group(1))
            if row_no > 99:
                continue
            marker = match.group(0).strip()
            key = (row_no, marker)
            if key not in seen:
                rows.append(key)
                seen.add(key)
    rows.sort(key=lambda item: text.find(item[1]))
    return rows


def team_payload(config: dict[str, Any], ref: str) -> tuple[str, str, str]:
    team = config["teams"][ref]
    return team["team"], team.get("lead", ""), team.get("mp", "")


def classify_by_regex_rule(config: dict[str, Any], rule: dict[str, Any], text: str) -> dict[str, str] | None:
    include = rule.get("include_regex", "")
    if not include:
        return None
    try:
        matched = re.search(include, text, re.IGNORECASE)
    except re.error as exc:
        raise ValueError(f"Regex INCLUDE lỗi ở rule {rule.get('id')}: {exc}") from exc
    if not matched:
        return None

    exclude = rule.get("exclude_regex", "")
    if exclude:
        try:
            if re.search(exclude, text, re.IGNORECASE):
                return None
        except re.error as exc:
            raise ValueError(f"Regex EXCLUDE lỗi ở rule {rule.get('id')}: {exc}") from exc

    team, lead, mp = team_payload(config, rule["ref"])
    return {
        "Tổ đề xuất": team,
        "REF (TAG NAME)": rule["ref"],
        "Nhóm hỏng hóc": rule.get("group", ""),
        "Rule ID": rule.get("id", ""),
        "Keyword khớp": matched.group(0)[:120],
        "Độ tin cậy": rule.get("confidence", ""),
        "Tổ trưởng": lead,
        "MP phụ trách": mp,
        "Hàng ghế nhận diện": "",
        "Khoang nhận diện": "",
    }


def cabin_for_row(config: dict[str, Any], ac_type_value: object, row_no: int) -> tuple[str | None, str | None]:
    ac_type = re.sub(r"\s+", " ", clean_text(ac_type_value).upper())
    for cabin_rule in config.get("cabin_rules", []):
        aircraft_regex = cabin_rule.get("aircraft_regex", "")
        if aircraft_regex and not re.search(aircraft_regex, ac_type, re.IGNORECASE):
            continue
        from_row = int(cabin_rule.get("from_row") or 1)
        to_row = cabin_rule.get("to_row")
        if row_no < from_row:
            continue
        if to_row is not None and row_no > int(to_row):
            continue
        return cabin_rule.get("cabin"), cabin_rule.get("ref")
    return None, None


def classify_by_seat_row(config: dict[str, Any], record: dict[str, object], text: str) -> dict[str, str] | None:
    candidates: list[tuple[str, str, int, str]] = []
    for row_no, marker in detect_seat_rows(text):
        cabin, ref = cabin_for_row(config, record.get("AC Type"), row_no)
        if cabin and ref:
            candidates.append((cabin, ref, row_no, marker))
    if not candidates:
        return None

    cabin_rank = {"KHOANG Y": 3, "KHOANG YD": 2, "KHOANG C": 1}
    cabin, ref, row_no, marker = max(candidates, key=lambda item: cabin_rank.get(item[0], 0))
    team, lead, mp = team_payload(config, ref)
    if cabin == "KHOANG C":
        rule_id = "SEAT-C-ROW-01"
        group = "Khoang C theo hàng ghế"
    elif cabin == "KHOANG YD":
        rule_id = "SEAT-C-YD-ROW-01"
        group = "Khoang YD theo hàng ghế"
    else:
        rule_id = "SEAT-Y-ROW-01"
        group = "Khoang Y theo hàng ghế"

    return {
        "Tổ đề xuất": team,
        "REF (TAG NAME)": ref,
        "Nhóm hỏng hóc": group,
        "Rule ID": rule_id,
        "Keyword khớp": marker,
        "Độ tin cậy": "Cao",
        "Tổ trưởng": lead,
        "MP phụ trách": mp,
        "Hàng ghế nhận diện": str(row_no),
        "Khoang nhận diện": cabin,
    }


def classify_record(config: dict[str, Any], record: dict[str, object]) -> dict[str, str]:
    text = classify_text(record)
    rules = sorted(config["rules"], key=lambda item: int(item.get("priority", 999)))

    for rule in rules:
        if rule.get("row_rule") or int(rule.get("priority", 999)) >= 120:
            continue
        result = classify_by_regex_rule(config, rule, text)
        if result:
            return result

    result = classify_by_seat_row(config, record, text)
    if result:
        return result

    for rule in rules:
        if rule.get("row_rule") or int(rule.get("priority", 999)) < 120:
            continue
        result = classify_by_regex_rule(config, rule, text)
        if result:
            return result

    team, lead, mp = team_payload(config, "REVIEW")
    return {
        "Tổ đề xuất": team,
        "REF (TAG NAME)": "REVIEW",
        "Nhóm hỏng hóc": "Chưa phân loại",
        "Rule ID": "REV-UNK-01",
        "Keyword khớp": "",
        "Độ tin cậy": "Thấp",
        "Tổ trưởng": lead,
        "MP phụ trách": mp,
        "Hàng ghế nhận diện": "",
        "Khoang nhận diện": "",
    }


def add_or_replace_classification_columns(ws, headers: list[str]) -> int:
    existing = {normalize_header(cell.value): cell.column for cell in ws[1]}
    first_existing = [existing[col] for col in CLASSIFICATION_COLUMNS if col in existing]
    if first_existing:
        start_col = min(first_existing)
        for offset, col_name in enumerate(CLASSIFICATION_COLUMNS):
            ws.cell(row=1, column=start_col + offset).value = col_name
        return start_col

    start_col = len(headers) + 1
    template = ws.cell(row=1, column=len(headers))
    for offset, col_name in enumerate(CLASSIFICATION_COLUMNS):
        cell = ws.cell(row=1, column=start_col + offset)
        cell.value = col_name
        if template.has_style:
            cell._style = copy(template._style)
        else:
            cell.fill = PatternFill("solid", fgColor="1F4E78")
            cell.font = Font(color="FFFFFF", bold=True)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    return start_col


def style_table(ws, freeze: str = "A2") -> None:
    ws.freeze_panes = freeze
    ws.auto_filter.ref = ws.dimensions
    ws.sheet_view.showGridLines = False
    header_fill = PatternFill("solid", fgColor="1F4E78")
    header_font = Font(color="FFFFFF", bold=True)
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
    for col in ws.columns:
        letter = get_column_letter(col[0].column)
        max_len = max(len(clean_text(cell.value)) for cell in col[:200])
        ws.column_dimensions[letter].width = min(max(max_len + 2, 10), 48)


def append_summary_sheet(wb, classified_rows: list[dict[str, str]]) -> None:
    if "Thong ke phan loai" in wb.sheetnames:
        del wb["Thong ke phan loai"]
    ws = wb.create_sheet("Thong ke phan loai")
    team_counts = Counter(row["Tổ đề xuất"] for row in classified_rows)
    rule_counts = Counter(row["Rule ID"] for row in classified_rows)
    cabin_counts = Counter(row["Khoang nhận diện"] or "(không nhận diện hàng ghế)" for row in classified_rows)

    ws.append(["Chỉ tiêu", "Giá trị"])
    ws.append(["Tổng số dòng phân loại", len(classified_rows)])
    ws.append(["Số dòng cần rà soát thủ công", team_counts.get("Cần rà soát thủ công", 0)])
    ws.append([])
    ws.append(["Tổ đề xuất", "Số dòng"])
    for team, count in team_counts.most_common():
        ws.append([team, count])
    ws.append([])
    ws.append(["Rule ID", "Số dòng"])
    for rule_id, count in rule_counts.most_common():
        ws.append([rule_id, count])
    ws.append([])
    ws.append(["Khoang nhận diện", "Số dòng"])
    for cabin, count in cabin_counts.most_common():
        ws.append([cabin, count])
    style_table(ws)


def append_rules_sheet(wb, config: dict[str, Any]) -> None:
    if "Quy tac ap dung" in wb.sheetnames:
        del wb["Quy tac ap dung"]
    ws = wb.create_sheet("Quy tac ap dung")
    ws.append(
        [
            "Độ ưu tiên",
            "Rule ID",
            "REF (TAG NAME)",
            "Nhóm hỏng hóc",
            "Mô tả",
            "Phạm vi",
            "Keyword INCLUDE (dễ đọc)",
            "Loại trừ (dễ đọc)",
            "Độ tin cậy",
        ]
    )
    for rule in sorted(config["rules"], key=lambda item: int(item.get("priority", 999))):
        ws.append(
            [
                rule.get("priority", ""),
                rule.get("id", ""),
                rule.get("ref", ""),
                rule.get("group", ""),
                rule.get("description", ""),
                rule.get("scope", ""),
                rule.get("include_friendly", rule.get("include_regex", "")),
                rule.get("exclude_friendly", ""),
                rule.get("confidence", ""),
            ]
        )
    style_table(ws)


def default_output_path(input_path: str | Path) -> Path:
    input_path = Path(input_path)
    return input_path.with_name(f"{input_path.stem}_phan_loai_to_chuyen_mon.xlsx")


def classify_workbook(
    input_path: str | Path,
    output_path: str | Path | None = None,
    config: dict[str, Any] | None = None,
    sheet_name: str | None = None,
) -> tuple[Path, Counter, int]:
    config = config or load_config()
    input_path = Path(input_path)
    output_path = Path(output_path) if output_path else default_output_path(input_path)

    wb = load_workbook(input_path)
    ws = wb[sheet_name] if sheet_name else wb.active
    headers = source_headers(ws)
    start_col = add_or_replace_classification_columns(ws, headers)
    classified_rows: list[dict[str, str]] = []

    for row_idx in range(2, ws.max_row + 1):
        record = {header: ws.cell(row=row_idx, column=col_idx + 1).value for col_idx, header in enumerate(headers)}
        if not row_has_business_text(record):
            continue

        classified = classify_record(config, record)
        classified_rows.append(classified)
        for offset, col_name in enumerate(CLASSIFICATION_COLUMNS):
            cell = ws.cell(row=row_idx, column=start_col + offset)
            cell.value = classified[col_name]
            cell.alignment = Alignment(vertical="top", wrap_text=True)

    for offset, col_name in enumerate(CLASSIFICATION_COLUMNS):
        col_idx = start_col + offset
        letter = get_column_letter(col_idx)
        width = 18
        if col_name in {"Nhóm hỏng hóc", "Keyword khớp", "MP phụ trách"}:
            width = 28
        elif col_name == "Tổ đề xuất":
            width = 34
        ws.column_dimensions[letter].width = width

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    for sheet in wb.worksheets:
        sheet.sheet_view.showGridLines = False

    append_summary_sheet(wb, classified_rows)
    append_rules_sheet(wb, config)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
    counts = Counter(row["Tổ đề xuất"] for row in classified_rows)
    return output_path, counts, len(classified_rows)


def validate_config(config: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    refs = set(config.get("teams", {}).keys())
    for rule in config.get("rules", []):
        rule_id = rule.get("id", "(không có Rule ID)")
        if rule.get("ref") not in refs:
            errors.append(f"{rule_id}: REF không có trong danh mục tổ")
        for field in ["include_regex", "exclude_regex"]:
            pattern = rule.get(field, "")
            if pattern:
                try:
                    re.compile(pattern, re.IGNORECASE)
                except re.error as exc:
                    errors.append(f"{rule_id}: {field} lỗi regex: {exc}")
    return errors
