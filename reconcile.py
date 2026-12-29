import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path


@dataclass
class Record:
    id: str
    day: date
    amount: int
    ref: str
    fee: int = 0


def load(path, has_fee=False):
    records = []
    with open(path, "r", encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        for row_number, row in enumerate(reader, start=2):
            try:
                amount = int(row["amount_paise"])
            except (TypeError, ValueError):
                raise ValueError(
                    f"{path}: row {row_number}: amount_paise is not a whole number"
                ) from None

            try:
                fee = int(row["fee_paise"]) if has_fee else 0
            except (TypeError, ValueError):
                raise ValueError(
                    f"{path}: row {row_number}: fee_paise is not a whole number"
                ) from None

            records.append(
                Record(
                    id=row["id"],
                    day=date.fromisoformat(row["date"]),
                    amount=amount,
                    ref=row["reference"].strip(),
                    fee=fee,
                )
            )
    return records


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    books = load(base_dir / "data" / "books.csv")
    bank = load(base_dir / "data" / "bank.csv", has_fee=True)

    for record in books:
        print(record)
    for record in bank:
        print(record)
