# Sales Summary

Calculates total sales per region and reports invalid rows instead of silently skipping them.

## Rules
- A row is rejected if the amount is empty or not a number, or the region is missing.
- Extra spaces and capitalisation in region names are cleaned (`" west "` becomes `West`).
- Zero and decimal amounts are accepted.

## Example

```python
rows = [
    {"region": "west ", "amount": "1200.50"},
    {"region": "North", "amount": ""},
]
totals, rejected = summarize_sales(rows)
```

Result:

```python
totals   = {"West": 1200.5}
rejected = [{"rows": {"region": "North", "amount": ""},
             "reason": "amount is missing"}]
```

## How to run
Requires Python 3.

```bash
python sales.py
```

The tests are in the same file. `All tests passed` means they succeeded.

## Limitations
- Each row must have `region` and `amount` keys, and `amount` must be text.
- Negative amounts are accepted.