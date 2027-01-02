# Sales Summary

Calculates total sales per region and reports invalid rows instead of silently skipping them.

## Rules
- `amount` can be text (`"1200.50"`) or a number (`500`). Zero and decimals are accepted.
- A row is rejected if `amount` is empty, `null` or not a number, or if `region` is missing or blank.
- Extra spaces and capitalisation in region names are cleaned (`" west "` becomes `West`).

## Example

```python
rows = [
    {"region": "west ", "amount": "1200.50"},
    {"region": "North", "amount": None},
]
totals, rejected = summarize_sales(rows)
```

Result:

```python
totals   = {"West": 1200.5}
rejected = [{"rows": {"region": "North", "amount": None},
             "reason": "amount is missing"}]
```

## How to run
Requires Python 3. No extra packages are needed.

```bash
python sales.py
```

This runs the tests, then prints the totals for `data.json`.

## Files

| File | Purpose |
|---|---|
| `sales.py` | Validation, totals, JSON loading and tests |
| `data.json` | Sample data |
| `broken.json` | Invalid JSON, used by a test |
| `not_list.json` | Valid JSON that isn't a list, used by a test |

## Limitations
- Each row must have `region` and `amount` keys.
- `region` must be text or `null`.
- Negative amounts, `nan` and `inf` are accepted.