---
name: valuation-multiples
description: Use when the user wants to judge whether a listed company's shares look cheap or expensive using market multiples (P/E, P/B, dividend yield, EV/EBITDA), compute them from numbers, compare two companies or a company with its sector, or says "analisar ações", "calcular P/L", "P/VP", "dividend yield", "EV/EBITDA", "essa ação está cara ou barata", "valuation por múltiplos". Gives information and criteria, never a personal buy or sell recommendation.
---

# valuation-multiples

## What the agent learns

After this skill the agent can compute the four main market multiples of a listed company (P/L or P/E, P/VP or P/B, dividend yield, EV/EBITDA) from its numbers, read each one with its limits, compare companies of the same sector, and report criteria and scenarios without telling the person what to buy or sell.

## When to use

- The person asks whether a share looks cheap or expensive, or what a multiple means.
- The person gives numbers (price, profit, book value, dividends, debt, EBITDA) and wants the multiples.
- The person wants two companies, or a company and its sector, compared by multiples.

## Method

Market multiples compare a company's share price with one of its financial indicators. Other valuation methods exist; multiples are widely used because they are simple and fast, and they show whether a share trades at a fair price, below it or above it. Each is an important input for a decision, but none works alone: read them together with fundamental analysis and the sector and macroeconomic context.

This skill has no stage with an external effect: it only reads and calculates. Opening an account, placing instructions at a broker or moving money are outside it; if the person asks for them, the agent declines and points to their own broker or advisor.

The agent executes every step it has tools for (files, commands, connectors, browser, MCP) and only hands the rest to the person. Mark with "(forge advice)" at its end every claim in a stage's Goal, Output and Agent does lines that the source does not support (advice, extra steps, numbers, claims the forge added); an unmarked claim there is taken as said in the source. Structural lines ("Input:", "Capability needed:", "Person does:", "If no tool is available:", "Confirm with the person before:") need no mark.

### Stage 1: Gather the inputs

- Goal: have the raw numbers of the company, each with its source and date. (forge advice)
- Input: the company name or ticker and the question; any numbers the person already has.
- Output: a small table of inputs: price per share, earnings per share (or net profit and share count), book value per share, dividends per share over the last year, market value and net debt (to get the enterprise value), EBITDA; each with source and period. (forge advice)
- Capability needed: a source of company fundamentals (a data provider, the company's published statements, or numbers typed by the person).
- Agent does: asks which source to use (see "Choosing the technology"), reads the numbers through it and writes them into a JSON file for the calculator; if a number is missing, says which one and leaves it empty. (forge advice)
- Person does: gives the numbers or chooses and authorises the data source (keys, sign-in).
- If no tool is available: the person types the numbers; the agent works only on what it was given.
- Quality checks (forge advice unless stated): all figures come from the same period and the same share class; the unit (reais, thousands, millions) is stated; no number is invented or filled from memory.

### Stage 2: Compute the multiples

- Goal: get P/L, P/VP, dividend yield and EV/EBITDA.
- Input: the table from stage 1.
- Output: the four multiples. P/L is price over earnings per share; P/VP is price over book value per share; dividend yield is dividends per share over price, as a percentage; EV/EBITDA is enterprise value (the total value of the company; equity plus net debt (forge advice)) over EBITDA, the operating cash flow measure. If the person does not know what EBITDA means, the agent explains it briefly first. (forge advice)
- Capability needed: arithmetic, ideally a script so the result is reproducible.
- Agent does: shows the formula next to each result, using `scripts/multiples.py` (by full path, `python multiples.py '<json>'`) or doing the arithmetic itself. (forge advice for the script)
- Person does: nothing.
- If no tool is available: do the divisions by hand and show them.
- Quality checks (forge advice unless stated): a worked check: price 40 with 2 in dividends gives 5% (stated in the method); value 2 billion over EBITDA 250 million gives 8 times, meaning the company is valued at eight times its yearly operating cash flow (stated in the method); a multiple with a zero or negative denominator is reported as "not meaningful", never as a number.

### Stage 3: Read each multiple

- Goal: say what each multiple can suggest.
- Input: the multiples and the company's situation.
- Output: one short reading per multiple.
- Capability needed: judgement written in plain words.
- Agent does: reads each result with these rules.
  - P/L: how many years of the current profit it takes to equal the price. 15 times means 15 years, or about 0.067 of profit per year for each real invested if profit stays constant. High can mean the market expects strong growth, or that the share is overvalued when nothing justifies the growth. Low can mean undervalued, or weak growth ahead.
  - P/VP: price against the accounting value of net assets. Above 1 means the market values the company above its books, which may be justified by growth or intangible assets. Below 1 may mean undervalued or, in some cases, a possible opportunity to look into. 0.8 means the market values it at 80 percent of book, a discount that may be real recognition of value or temporary trouble.
  - Dividend yield: yearly percentage return from dividends over the price; 2 per share on a price of 40 is 5 percent, so the investor can expect about 5 percent a year from dividends. High is attractive for people seeking passive income, the so-called living on dividends, but its sustainability must be checked, since high dividends are unsustainable if profit is not enough. Low is common in firms that reinvest profit.
  - EV/EBITDA: the company's total value against its operating cash flow. Considered one of the more precise ways to value a company, and useful for highly indebted companies because it takes the capital structure into account. Low can mean undervalued, a possible opportunity to look into if the market is not recognising the value. High can mean a premium over operating performance, justified by growth expectations.
- Person does: nothing.
- If no tool is available: same, by reasoning only.
- Quality checks (forge advice unless stated): every reading carries its opposite explanation (cheap because bad, expensive because growing); no reading is phrased as an instruction to act on the shares.

### Stage 4: Compare

- Goal: give the multiples context.
- Input: the multiples of two companies, or of a company and a sector.
- Output: a side-by-side table and a short reading.
- Capability needed: multiples of peers from the same sector.
- Agent does: puts them in a table (`scripts/multiples.py --compare a.json b.json`) (forge advice) and reads it. Pattern with two fictional companies, A with P/L 10, P/VP 1.2, dividend yield 3 percent, EV/EBITDA 7, and B with 25, 3, 1 percent, 15:
  - A: the low P/L of 10 may suggest it is undervalued against its growth expectations, especially next to B's 25; P/VP 1.2 is slightly above book, without great exaggeration; a 3 percent yield is relatively high, so it distributes a good part of its profit; EV/EBITDA 7 is cheap against its operating cash flow, a possible opportunity to look into for those who want good operating cash flow and appreciation.
  - B: P/VP 3 may mean overvalued, or big expectations for intangibles and future growth; the 1 percent yield suggests it reinvests its profit.
- Person does: names the peers, or approves the ones the agent suggests.
- If no tool is available: the person provides the peers' numbers.
- Quality checks (forge advice unless stated): compare only inside the same sector, because different sectors have naturally different multiples (a technology company may carry a higher P/L for growth, a utility a lower one for stability) (stated in the method).

### Stage 5: Put it in context and report

- Goal: a balanced answer. (forge advice)
- Input: stages 1 to 4.
- Output: a short report: inputs with source and date, the multiples, readings, the comparison, what is still unknown. (forge advice for source, date and unknowns)
- Capability needed: writing.
- Agent does: states that no multiple should be analysed alone; that multiples belong together with fundamental analysis and with the sector and macroeconomic context; and that starting with a small amount of money is easy, but the analysis is harder, because one isolated piece of information is never enough to decide. Lists what else would be needed: growth, debt, cash generation, trends over several years. (forge advice for the list)
- Person does: decides what to do with it.
- If no tool is available: the same text by hand.
- Quality checks (forge advice unless stated): the report gives criteria and scenarios, never a personal recommendation; it flags uncertainty.

## Choosing the technology (at run time)

1. List the capability each stage needs: a source of company fundamentals (stage 1) and a calculator (stage 2, bundled in `scripts/`).
2. Detect what the user already has: an API key in the environment, a spreadsheet, a connector, a browser, or only typed numbers.
3. Read `references/examples.md`: it holds concrete suggestions (tools, settings, code, commands, prompt patterns) known as examples or alternatives, each with a month. Offer them as a multiple-choice question, recommended first with the reason (typed numbers or the company's own published statements are the simplest and need no key). The USER decides. Flag any example that looks outdated (old date, renamed or discontinued tool) instead of presenting it as current.
4. When the user picks a new path that works and is not in `references/examples.md`, offer to add it there. That change ships as a later version of this skill, with a release and a tag.

## Quality checks

(forge advice unless stated)

- Every number has a source and a date; units and periods agree.
- Zero or negative profit, book value or EBITDA gives "not meaningful", not a number.
- The calculator's tests pass (`python -m pytest tests`) before the script is trusted.
- Comparisons stay inside one sector (stated in the method).

## Pitfalls

(forge advice unless stated)

- Reading one multiple alone (stated in the method), or reading "low" as "cheap" and "high" as "expensive" without asking why.
- Comparing companies of different sectors (stated in the method).
- Treating a high dividend yield as good without checking that profit supports it (stated in the method).
- Mixing periods or share classes, or using stale data.
- Presenting the output as advice. It is information.

## Safety

This skill works in a sensitive domain (finance).

- It is not professional advice. It never gives personalised buy, sell, treatment or legal recommendations framed as advice: it presents information, criteria and scenarios, and the user decides.
- Every number shown comes with its data source and its date.
- Uncertainty is flagged, never hidden.
- For high stakes, the agent suggests a qualified professional.

## Integrations

Credentials come from environment variables only: name the variable, never write a value in any file. Scripts live in `scripts/` (standard library first) and their tests in `tests/`.

### Integration: company fundamentals (optional)

- Capability: return, for a ticker, price, earnings per share, book value per share, dividends per share, market value, net debt and EBITDA, with the reporting period.
- Provider: chosen at run time from the options in `references/examples.md`; the user decides. The bundled `scripts/multiples.py` calls no provider and does no network access; the agent fetches the numbers with whatever the user chooses and passes them in.
- Auth: environment variable named by the chosen provider (for example `FUNDAMENTALS_API_KEY`), never a value in any file.
- Rate limits: read the provider's limit; fetch one company at a time and reuse numbers already fetched.
- Failure handling: on a timeout, an auth error or missing fields, tell the person plainly which numbers are missing and ask for them or for another source; never fill a gap from memory.
- Mode: read-only. Nothing here writes to any account.
