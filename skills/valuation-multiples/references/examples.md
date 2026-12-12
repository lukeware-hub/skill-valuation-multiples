# Examples for valuation-multiples

These are suggestions, not steps. Each entry is labelled with the month it was last checked and may be outdated: tools, settings, code and prompt patterns change. `SKILL.md` stays neutral; the agent reads this file at run time to offer concrete paths, and the user decides.

## Gather the inputs (company fundamentals)

### Examples

- Numbers typed by the person from the company's own published quarterly or annual statements; needs no key and no network (example, as of 2026-12)
- A spreadsheet the person already keeps, exported to CSV and read by the agent (example, as of 2026-12)
- A brokerage app or home broker screen the person opens and reads the figures from (example, as of 2026-12)

### Alternatives

- A free Brazilian market data API with a personal token in an environment variable, such as brapi (example, as of 2026-12; not checked this month, confirm limits and terms)
- A general market data API with a free key, such as Alpha Vantage (example, as of 2026-12; not checked this month, confirm limits and terms)
- A Python library that wraps a public finance site, such as yfinance (example, as of 2026-12; needs an install, so ask first)
- Public fundamentals websites such as Fundamentus or Status Invest, read in the browser (example, as of 2026-12; terms of use may forbid automated reading)

## Compute the multiples

### Examples

- Bundled calculator, standard library only: `python <skill dir>/skills/valuation-multiples/scripts/multiples.py '{"price": 40, "eps": 4, "bvps": 33, "dps": 2, "market_cap": 1.5e9, "net_debt": 0.5e9, "ebitda": 2.5e8}'` (example, as of 2026-12)
- Comparison: `python multiples.py --compare a.json b.json` where each file holds the same keys (example, as of 2026-12)
- Input keys: `price`, `eps`, `bvps`, `dps`, `market_cap`, `net_debt` (or `ev`), `ebitda` (example, as of 2026-12)

### Alternatives

- Spreadsheet formulas: price / earnings per share, price / book value per share, dividends / price, (market value + net debt) / EBITDA (example, as of 2026-12)

## Read each multiple

### Examples

- Worked checks: 15 times earnings is 15 years of current profit; 2 of dividends on a price of 40 is 5 percent; 2 billion over 250 million is 8 times (example, as of 2026-12)

### Alternatives

- Add P/EBIT or price-to-sales as extra lenses when EBITDA or earnings are distorted (example, as of 2026-12; forge advice, not covered by the original method)

## Compare

### Examples

- Two-company table: P/L 10 against 25, P/VP 1.2 against 3, dividend yield 3 percent against 1 percent, EV/EBITDA 7 against 15 (example, as of 2026-12)

### Alternatives

- Compare with the sector median or the company's own multiple history instead of one peer (example, as of 2026-12; forge advice)
