import sys
import tempfile
import unittest
from pathlib import Path


TEST_DIR = Path(__file__).resolve().parent
PROJECT_DIR = TEST_DIR.parent
sys.path.insert(0, str(PROJECT_DIR))

from reconcile import load


class LoaderTests(unittest.TestCase):
    def test_loads_five_book_records(self):
        books_path = PROJECT_DIR / "data" / "books.csv"
        records = load(books_path)
        self.assertEqual(len(records), 5)

    def test_fractional_amount_raises_value_error(self):
        csv_text = (
            "id,date,amount_paise,reference\n"
            "B1,2026-12-01,1500.50,ORD1001\n"
        )

        with tempfile.TemporaryDirectory(dir=TEST_DIR) as temp_dir:
            temp_path = Path(temp_dir) / "fractional.csv"
            temp_path.write_text(csv_text, encoding="utf-8")

            with self.assertRaisesRegex(
                ValueError,
                r".*fractional\.csv.*row 2.*",
            ):
                load(temp_path)


if __name__ == "__main__":
    unittest.main()
