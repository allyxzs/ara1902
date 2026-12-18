"""Pantry Inventory Keeper core: stock, expiry and shopping-gap analysis."""

from datetime import date

EXPIRING_WINDOW_DAYS = 7


def _parse_date(value, field):
    try:
        return date.fromisoformat(str(value))
    except ValueError:
        raise ValueError("%s must be an ISO date YYYY-MM-DD, got %r" % (field, value))


def check_pantry(req):
    if not isinstance(req, dict) or not req.get("items"):
        raise ValueError("request needs a non-empty items list")
    today = _parse_date(req.get("today", "2026-12-18"), "today")
    items = []
    for raw in req["items"]:
        try:
            name = str(raw["name"]).strip()
            qty = float(raw["qty"])
            min_qty = float(raw.get("min_qty", 0))
            unit_price = float(raw.get("unit_price", 0))
        except (KeyError, TypeError, ValueError):
            raise ValueError("invalid pantry item %r" % (raw,))
        if not name or qty < 0 or min_qty < 0 or unit_price < 0:
            raise ValueError("invalid pantry item %r" % (raw,))
        expires = _parse_date(raw["expires"], "expires") if raw.get("expires") else None
        days = (expires - today).days if expires else None
        if days is not None and days < 0:
            status = "expired"
        elif days is not None and days <= EXPIRING_WINDOW_DAYS:
            status = "expiring"
        else:
            status = "ok"
        low = qty < min_qty
        deficit = max(min_qty - qty, 0.0)
        buy = deficit
        if status == "expired":
            buy = max(buy, min_qty)  # replace expired stock at minimum level
        items.append({
            "name": name,
            "qty": qty,
            "unit": str(raw.get("unit", "un")),
            "min_qty": min_qty,
            "category": str(raw.get("category", "pantry")),
            "expires": expires.isoformat() if expires else None,
            "days_to_expiry": days,
            "status": status,
            "low": low,
            "fill_pct": round(min(qty / (min_qty * 2), 1.0) * 100) if min_qty > 0 else 100,
            "value": round(qty * unit_price, 2),
            "buy_qty": round(buy, 3),
        })
    items.sort(key=lambda i: (i["days_to_expiry"] is None,
                              i["days_to_expiry"] if i["days_to_expiry"] is not None else 0,
                              i["name"]))
    shopping = [{"name": i["name"], "buy_qty": i["buy_qty"], "unit": i["unit"],
                 "reason": "expired" if i["status"] == "expired" else "low"}
                for i in items if i["buy_qty"] > 0]
    return {
        "today": today.isoformat(),
        "items": items,
        "shopping": shopping,
        "total_items": len(items),
        "expired": sum(1 for i in items if i["status"] == "expired"),
        "expiring": sum(1 for i in items if i["status"] == "expiring"),
        "low": sum(1 for i in items if i["low"]),
        "value_at_risk": round(sum(i["value"] for i in items if i["status"] != "ok"), 2),
        "total_value": round(sum(i["value"] for i in items), 2),
    }


def demo_request():
    return {"today": "2026-12-18", "items": [
        {"name": "rice", "qty": 4, "unit": "kg", "min_qty": 2, "category": "grains", "unit_price": 6.0, "expires": "2027-06-30"},
        {"name": "beans", "qty": 1, "unit": "kg", "min_qty": 2, "category": "grains", "unit_price": 8.0, "expires": "2027-03-15"},
        {"name": "coffee", "qty": 500, "unit": "g", "min_qty": 500, "category": "drinks", "unit_price": 0.04, "expires": "2026-12-25"},
        {"name": "olive oil", "qty": 1, "unit": "l", "min_qty": 1, "category": "oils", "unit_price": 32.0, "expires": "2027-09-01"},
        {"name": "milk", "qty": 2, "unit": "l", "min_qty": 2, "category": "dairy", "unit_price": 5.5, "expires": "2026-12-20"},
        {"name": "yogurt", "qty": 4, "unit": "un", "min_qty": 2, "category": "dairy", "unit_price": 3.0, "expires": "2026-12-15"},
        {"name": "flour", "qty": 800, "unit": "g", "min_qty": 1000, "category": "grains", "unit_price": 0.006, "expires": "2027-02-10"},
        {"name": "sugar", "qty": 1, "unit": "kg", "min_qty": 1, "category": "baking", "unit_price": 4.5, "expires": "2027-12-01"},
        {"name": "canned tomato", "qty": 3, "unit": "un", "min_qty": 4, "category": "cans", "unit_price": 6.0, "expires": "2027-08-20"},
        {"name": "pasta", "qty": 2, "unit": "kg", "min_qty": 1, "category": "grains", "unit_price": 7.0, "expires": "2026-12-24"},
    ]}
