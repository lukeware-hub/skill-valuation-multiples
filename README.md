# skill-valuation-multiples

English | [Português](README.pt-BR.md)

A Claude Code plugin with one skill, `valuation-multiples`.

Teaches the agent to read and compute the main market multiples (P/E, P/B, dividend yield, EV/EBITDA), interpret them in context and compare companies, with a small calculator script.

## What the agent learns

After this skill the agent can compute the four main market multiples of a listed company (P/E, P/B, dividend yield, EV/EBITDA) from its numbers, read each one with its limits, compare companies of the same sector, and report criteria and scenarios without telling you what to buy or sell.

The method has five stages: gather the inputs with source and date, compute the multiples (a bundled standard-library calculator), read each multiple, compare inside one sector, and report with context. The data source is chosen at run time.

## Requirements

- [Claude Code](https://docs.claude.com/en/docs/claude-code) or Claude Cowork (the Claude desktop app)

## Install

**Option A: inside Claude Code** (type these in the chat box):

```
/plugin marketplace add lukeware-hub/skill-valuation-multiples
/plugin install skill-valuation-multiples@skill-valuation-multiples
```

**Option B: from a terminal:**

```
claude plugin marketplace add lukeware-hub/skill-valuation-multiples
claude plugin install skill-valuation-multiples@skill-valuation-multiples
```

**Option C: ask Claude.** Say: "install the skill-valuation-multiples plugin from the lukeware-hub/skill-valuation-multiples marketplace".
Claude runs the commands of option B.

**Option D: Claude desktop app / Cowork.** In the app's plugin settings, add the marketplace `lukeware-hub/skill-valuation-multiples` and install `skill-valuation-multiples`, or ask Claude there: "install the skill-valuation-multiples plugin from the lukeware-hub/skill-valuation-multiples marketplace". The exact menu path may change between app versions; if you do not find it, use the ask-Claude way.

Then **start a new Claude Code session** (or restart the app) so the skill is loaded. Check it with
`claude plugin list`: you should see `skill-valuation-multiples@skill-valuation-multiples`, status enabled.

## Use it

Ask Claude Code in your own words; the skill is chosen from its description. At run time it lists what each stage
needs, detects what you already have and asks you to choose the technology.

| You ask | What happens |
| --- | --- |
| "Is this share cheap? price 40, profit per share 2.67, dividends 2" | The agent computes P/E and dividend yield, reads them with their limits and asks for the missing numbers (book value, EBITDA, net debt) |
| "Compare company A and company B by multiples" | Side-by-side table, a reading of each multiple, and a note that the comparison only holds within one sector |
| "What does a P/B of 0.8 mean?" | A plain explanation with the opposite case (cheap, or in temporary trouble) |

## Limits

- Information only: not investment advice, no personal buy or sell recommendation. For high stakes, talk to a qualified professional.
- A multiple alone is not a verdict; the skill does not cover full fundamental analysis, discounted cash flow or macro views.
- The bundled calculator does no network access; fetching fundamentals depends on the provider you choose, and every number must carry its source and date.

## Examples (may be outdated)

See [`references/examples.md`](skills/valuation-multiples/references/examples.md): the tools, settings, code and prompt patterns known as examples and their alternatives, each labelled with a month. They are non-binding suggestions the skill offers at run time, never steps of the skill.

## Update and uninstall

Update (then start a new session):

```
claude plugin marketplace update skill-valuation-multiples
claude plugin update skill-valuation-multiples@skill-valuation-multiples
```

Uninstall:

```
claude plugin uninstall skill-valuation-multiples@skill-valuation-multiples
claude plugin marketplace remove skill-valuation-multiples
```

## License

[MIT](LICENSE)
