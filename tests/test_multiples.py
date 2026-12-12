import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "skills" / "valuation-multiples" / "scripts"))
import multiples as m  # noqa: E402


def test_price_earnings_of_15_pays_back_in_15_years():
    assert m.price_earnings(30, 2) == 15
    assert m.earnings_yield(30, 2) == pytest.approx(0.0667, abs=1e-4)


def test_price_book_below_one_means_below_book_value():
    assert m.price_book(8, 10) == pytest.approx(0.8)


def test_dividend_yield_two_on_forty_is_five_percent():
    assert m.dividend_yield(2, 40) == pytest.approx(0.05)


def test_ev_ebitda_two_billion_on_250_million_is_eight():
    assert m.ev_ebitda(2e9, 250e6) == 8


def test_enterprise_value_adds_net_debt():
    assert m.enterprise_value(1.5e9, 0.5e9) == 2e9


@pytest.mark.parametrize("fn,args", [
    (m.price_earnings, (10, 0)), (m.price_earnings, (10, -1)), (m.price_book, (10, 0)),
    (m.dividend_yield, (1, 0)), (m.ev_ebitda, (1e9, 0)), (m.ev_ebitda, (1e9, -5)),
    (m.price_earnings, (None, 2)), (m.price_earnings, ("10", 2)), (m.price_earnings, (True, 2)),
])
def test_invalid_denominators_give_none_not_a_guess(fn, args):
    assert fn(*args) is None


def test_compute_reports_missing_inputs_in_notes():
    r = m.compute({"price": 40, "eps": 4})
    assert r["multiples"]["pe"] == 10
    assert r["multiples"]["pb"] is None
    assert any(n.startswith("pb:") for n in r["notes"])
    assert any(n.startswith("ev_ebitda:") for n in r["notes"])


def test_compute_uses_market_cap_and_net_debt_when_ev_is_missing():
    r = m.compute({"market_cap": 1.5e9, "net_debt": 0.5e9, "ebitda": 250e6})
    assert r["multiples"]["ev"] == 2e9
    assert r["multiples"]["ev_ebitda"] == 8


def test_compare_two_companies():
    a = {"price": 10, "eps": 1, "bvps": 10 / 1.2, "dps": 0.3}
    b = {"price": 25, "eps": 1, "bvps": 25 / 3, "dps": 0.25}
    r = m.compare(a, b)
    assert r["pe"] == {"a": 10, "b": 25}
    assert r["pb"]["a"] == pytest.approx(1.2)
    assert r["dividend_yield"]["a"] == pytest.approx(0.03)


def test_cli_single_and_compare(tmp_path, capsys):
    assert m.main(["x", json.dumps({"price": 40, "eps": 4})]) == 0
    assert json.loads(capsys.readouterr().out)["multiples"]["pe"] == 10
    fa, fb = tmp_path / "a.json", tmp_path / "b.json"
    fa.write_text(json.dumps({"price": 10, "eps": 1}), encoding="utf-8")
    fb.write_text(json.dumps({"price": 25, "eps": 1}), encoding="utf-8")
    assert m.main(["x", "--compare", str(fa), str(fb)]) == 0
    assert json.loads(capsys.readouterr().out)["pe"] == {"a": 10, "b": 25}
    assert m.main(["x"]) == 2
