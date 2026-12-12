"""Market multiples calculator (standard library only, no network).

Usage:
  python multiples.py '{"price": 40, "eps": 2.67, "bvps": 33, "dps": 2,
                        "market_cap": 8e9, "net_debt": 2e9, "ebitda": 1.25e9}'
  python multiples.py --compare a.json b.json

Every input is optional; a multiple is computed only when its inputs are present and valid.
A missing, zero or negative denominator yields None plus a note, never a guessed number.
"""
import json
import sys


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def price_earnings(price, eps):
    """P/E: price divided by earnings per share. None when eps <= 0 (no meaningful multiple)."""
    if not (_num(price) and _num(eps)) or eps <= 0 or price < 0:
        return None
    return price / eps


def price_book(price, bvps):
    """P/B: price divided by book value per share. None when book value <= 0."""
    if not (_num(price) and _num(bvps)) or bvps <= 0 or price < 0:
        return None
    return price / bvps


def dividend_yield(dps, price):
    """Dividend yield as a fraction: dividends per share over price."""
    if not (_num(dps) and _num(price)) or price <= 0 or dps < 0:
        return None
    return dps / price


def earnings_yield(price, eps):
    """Earnings per real invested (the inverse of P/E), for example 1/15 = 0.067."""
    pe = price_earnings(price, eps)
    return None if pe is None else 1 / pe


def enterprise_value(market_cap, net_debt):
    """EV = market value of equity + net debt."""
    if not (_num(market_cap) and _num(net_debt)) or market_cap < 0:
        return None
    return market_cap + net_debt


def ev_ebitda(ev, ebitda):
    """EV/EBITDA. None when EBITDA <= 0."""
    if not (_num(ev) and _num(ebitda)) or ebitda <= 0:
        return None
    return ev / ebitda


def compute(d):
    """Return {"multiples": {...}, "notes": [...]} from a dict of raw numbers."""
    ev = d.get("ev")
    if ev is None:
        ev = enterprise_value(d.get("market_cap"), d.get("net_debt"))
    out = {
        "pe": price_earnings(d.get("price"), d.get("eps")),
        "pb": price_book(d.get("price"), d.get("bvps")),
        "dividend_yield": dividend_yield(d.get("dps"), d.get("price")),
        "earnings_yield": earnings_yield(d.get("price"), d.get("eps")),
        "ev": ev,
        "ev_ebitda": ev_ebitda(ev, d.get("ebitda")),
    }
    needs = {"pe": ("price", "eps"), "pb": ("price", "bvps"), "dividend_yield": ("dps", "price"),
             "ev_ebitda": ("ev or market_cap+net_debt", "ebitda")}
    notes = [f"{k}: not computed (needs {' and '.join(v)} with valid, positive denominators)"
             for k, v in needs.items() if out[k] is None]
    notes.append("Each multiple alone is not a verdict: compare with the same sector and with the "
                 "company's own history, and cite the source and date of every input.")
    return {"multiples": out, "notes": notes}


def compare(a, b):
    """Side by side multiples of two companies (dicts of raw numbers)."""
    ca, cb = compute(a)["multiples"], compute(b)["multiples"]
    return {k: {"a": ca[k], "b": cb[k]} for k in ("pe", "pb", "dividend_yield", "ev_ebitda")}


def main(argv):
    if len(argv) == 4 and argv[1] == "--compare":
        with open(argv[2], encoding="utf-8") as fa, open(argv[3], encoding="utf-8") as fb:
            print(json.dumps(compare(json.load(fa), json.load(fb)), indent=2))
        return 0
    if len(argv) == 2:
        print(json.dumps(compute(json.loads(argv[1])), indent=2, ensure_ascii=False))
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
