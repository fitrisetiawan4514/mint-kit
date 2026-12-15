# mint-kit

Small CSV expense summaries. Python 3.9+, standard library only.

## Use

    from mint_kit import summarize_csv

    totals = summarize_csv("category,amount\nfood,2.50\nfood,0.25\n")
    assert totals == {"food": 275}

## Notes

- Input needs exactly `category` and `amount` columns, in either order.
- An optional leading Unicode BOM (`U+FEFF`) is accepted.
- Categories are trimmed; totals are sorted by category.
- Amounts are nonnegative decimals with at most two fractional digits.
- Results use integer cents, avoiding floating-point rounding.
- Invalid input raises `ValueError`; header-only input returns `{}`.
- Use one currency per input; no currency conversion is performed.

## Tests

Run `python -m unittest -v`. Tests use no files, clocks, or network.

Maintained by Fitri Foster, Jakarta.
