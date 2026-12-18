"""Small CSV expense summaries with exact integer-cent arithmetic."""

import csv
import io
import re

_AMOUNT = re.compile(r"[0-9]+(?:\.[0-9]{1,2})?")


def summarize_csv(text: str) -> dict[str, int]:
    """Return category totals in cents, sorted by category.

    Require category and amount columns. Accept an optional leading BOM.
    Amounts must be nonnegative, plain decimals with at most two fractional digits.
    """
    reader = csv.DictReader(
        io.StringIO(text.removeprefix("\ufeff"), newline=""), strict=True
    )
    totals: dict[str, int] = {}
    try:
        headers = reader.fieldnames
        if not headers or len(headers) != 2 or set(headers) != {"category", "amount"}:
            raise ValueError("expected category and amount columns")
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"line {reader.line_num}: expected two fields")
            category = row["category"].strip()
            amount = row["amount"].strip()
            if not category or not _AMOUNT.fullmatch(amount):
                raise ValueError(f"line {reader.line_num}: invalid category or amount")
            whole, _, fraction = amount.partition(".")
            cents = int(whole) * 100 + int(fraction.ljust(2, "0"))
            totals[category] = totals.get(category, 0) + cents
    except csv.Error as exc:
        raise ValueError(f"invalid CSV: {exc}") from exc
    return dict(sorted(totals.items()))
