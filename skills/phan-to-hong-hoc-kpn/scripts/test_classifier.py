"""Regression checks for the bundled KPN rules and workbook output."""
import shutil
import unittest
import uuid
from contextlib import contextmanager
from pathlib import Path

from openpyxl import Workbook, load_workbook

from classifier_engine import (
    CLASSIFICATION_COLUMNS, classify_record, classify_workbook,
    detect_seat_rows, load_config, validate_config,
)
from classify_kpn import DEFAULT_RULES


@contextmanager
def test_directory():
    folder = Path.cwd() / ("kpn-test-" + uuid.uuid4().hex)
    folder.mkdir()
    try:
        yield folder
    finally:
        shutil.rmtree(folder)


class ClassifierTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = load_config(DEFAULT_RULES)

    def test_config(self):
        self.assertEqual(validate_config(self.config), [])

    def test_teams(self):
        cases = [
            ("A350", "PED INOP SEAT 20A", "IFE"),
            ("A350", "COVER AT SEAT 20A TORN", "RTVD"),
            ("A350", "CEILING LIGHT SEAT 20A INOP", "OTHER"),
            ("A350", "SEAT 2A RECLINE INOP", "SAFRAN"),
            ("B787", "SEAT 12A RECLINE INOP", "CCYD"),
            ("A350", "SEAT 20A RECLINE INOP", "YSEAT"),
            ("A321 CEO", "SEAT 4A RECLINE INOP", "CCYD"),
            ("A321 CEO", "SEAT 5A RECLINE INOP", "YSEAT"),
            ("A321 NEO", "SEAT 2A RECLINE INOP", "CCYD"),
            ("A321 NEO", "SEAT 3A RECLINE INOP", "YSEAT"),
            ("#N/A", "POS 035", "YSEAT"),
            ("B223", "SEAT 2A", "YSEAT"),
            ("A320", "SEAT 2A", "YSEAT"),
            ("ATR72", "SEAT 2A", "YSEAT"),
            ("A350", "UNKNOWN XYZ", "REVIEW"),
        ]
        for aircraft, text, ref in cases:
            with self.subTest(aircraft=aircraft, text=text):
                result = classify_record(self.config, {"AC Type": aircraft, "Info": text})
                self.assertEqual(result["REF (TAG NAME)"], ref)

    def test_positions(self):
        cases = {"SEAT 12A": 12, "SEATROW 16ABC": 16, "ROW 28": 28,
                 "20ABC": 20, "POS Y12": 12, "POS 035": 35,
                 "SEAT BACK 4D": 4, "OVERHEAD LOCKER 16ABC": 16}
        for text, row in cases.items():
            with self.subTest(text=text):
                self.assertIn(row, [number for number, _ in detect_seat_rows(text)])

    def test_workbook_preserves_source_and_sheets(self):
        with test_directory() as folder:
            source = Path(folder) / "source.xlsx"
            target = Path(folder) / "output.xlsx"
            wb = Workbook()
            wb.active.title = "Notes"
            wb.active.append(["keep this"])
            ws = wb.create_sheet("Data")
            ws.append(["Wo No", "AC Type", "Info"])
            ws.append([123, "A350", "PED INOP SEAT 20A"])
            ws.append([None, None, None])
            ws.append([124, "A350", "COVER AT SEAT 20A TORN"])
            wb.save(source)
            before = source.read_bytes()
            _, counts, total = classify_workbook(source, target, self.config, sheet_name="Data")
            self.assertEqual(total, 2)
            self.assertEqual(sum(counts.values()), 2)
            self.assertEqual(source.read_bytes(), before)
            output = load_workbook(target)
            self.assertEqual(output["Notes"]["A1"].value, "keep this")
            self.assertEqual([c.value for c in output["Data"][1]][3:], CLASSIFICATION_COLUMNS)
            self.assertEqual(output["Data"]["A4"].value, 124)
            self.assertIn("Thong ke phan loai", output.sheetnames)
            self.assertIn("Quy tac ap dung", output.sheetnames)
            output.close()


if __name__ == "__main__":
    unittest.main()
