rows = [
    {"region": "    ",  "amount": "1200"},
    {"region": "West", "amount": "800"},
    {"region": "North", "amount": ""},
    {"region": "North", "amount": "500"},
    {"region": None,    "amount": "300"},
    {"region": "South", "amount": "abc"},
]


def summarize_sales(rows):
    total_sales = {}
    rejected_rows = []

    for i in rows:
        reject = {}
        region = i["region"]
        amount = i["amount"].strip()

        if not amount:
            reject["rows"] = i
            reject["reason"] = "amount is missing"
            rejected_rows.append(reject)
            continue

        try:
            amount = float(amount)
        except ValueError:
            reject["rows"] = i
            reject["reason"] = "amount is not number"
            rejected_rows.append(reject)
            continue

        if not region or not region.strip().capitalize():
            reject["rows"] = i
            reject["reason"] = "region is missing"
            rejected_rows.append(reject)
            continue

        cap_region = region.strip().capitalize()

        if cap_region not in total_sales:
            total_sales[cap_region] = amount
        else:
            total_sales[cap_region] += amount

    return total_sales, rejected_rows

# total_sales, rejected_rows = summarize_sales(rows)

totals, rejected = summarize_sales([{"region": "North", "amount": ""}])
assert rejected[0]["reason"] == "amount is missing"

totals, rejected = summarize_sales([{"region": "North", "amount": "0"}])
assert totals == {"North": 0}
assert rejected == []

print("All tests passed")