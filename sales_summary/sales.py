import json
from pathlib import Path

FOLDER = Path(__file__).parent


def validate_row(row):
    """Return (region, amount), or raise ValueError with the reason."""
    raw = row["amount"]
    text = "" if raw is None else str(raw).strip()
    if not text:
        raise ValueError("amount is missing")

    try:
        amount = float(text)
    except ValueError:
        raise ValueError("amount is not number") from None

    region = (row["region"] or "").strip().capitalize()
    if not region:
        raise ValueError("region is missing")

    return region, amount


def summarize_sales(rows):
    totals = {}
    rejected = []

    for row in rows:
        try:
            region, amount = validate_row(row)
        except ValueError as error:
            rejected.append({"rows": row, "reason": str(error)})
            continue
        totals[region] = totals.get(region, 0) + amount

    return totals, rejected


def load_rows(path):
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON in {path}: {error}") from error

    if not isinstance(data, list):
        raise ValueError(f"Expected a list in {path}")
    return data


def run_tests():
    def check(amount):
        return summarize_sales([{"region": "West", "amount": amount}])

    assert check(500) == ({"West": 500.0}, [])
    assert check("0") == ({"West": 0.0}, [])
    assert check("")[1][0]["reason"] == "amount is missing"
    assert check(None)[1][0]["reason"] == "amount is missing"
    assert check("abc")[1][0]["reason"] == "amount is not number"

    for name in ["broken.json", "not_list.json"]:
        try:
            load_rows(FOLDER / name)
            raise AssertionError(f"{name} should have failed")
        except ValueError:
            pass

    print("All tests passed")


if __name__ == "__main__":
    run_tests()
    totals, rejected = summarize_sales(load_rows(FOLDER / "data.json"))
    print(totals)