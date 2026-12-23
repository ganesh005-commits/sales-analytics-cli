def calculate_total(units: int, price: float) -> float:
    if units < 0 or price < 0:
        raise ValueError("Units and price must be non-negative")
    return round(units * price, 2)


def summarize_region(records: list[dict]) -> dict:
    summary = {}
    for row in records:
        region = row.get("region", "unknown")
        total = calculate_total(row["units"], row["price"])
        summary[region] = round(summary.get(region, 0.0) + total, 2)
    return summary
