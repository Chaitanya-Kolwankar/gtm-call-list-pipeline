# GTM call-list pipeline

Give it a list of company domains and a client config. It cleans and dedupes them into one account table, checks each
company's website and careers page, scores every account with a written reason, routes it to a rep, and writes a short
research brief and first email for the best ones. The output is today's ranked call list plus import files for your
tools and an offline dashboard. It runs end to end with no API keys.

This repo is the product and the client configs. The engine is [gtm-kit](https://github.com/Chaitanya-Kolwankar/gtm-kit).

## Who it's for

Agencies and outbound teams that run campaigns for several clients and want the same setup each time: one account
table per client, a ranked list with reasons, and research done before the first call.

## What you get each run

Everything lands in `out/<client>/`:

- **Ranked call list** (`call_list_<date>.csv`): score, the reasons behind it, owner, hiring signal, brief status.
- **Briefs and first email** for the top N accounts, checked against the source text, with a "needs review" flag.
- **Clay and sequencer CSVs** (`clay_import.csv`, `sequencer_import.csv`). Nothing is sent.
- **Slack and HubSpot payloads** in `payloads/`. Dry-run by default; they only go out with `--live`.
- **Dashboard** (`console.html`): one offline file, no network calls.
- `metrics.json` with coverage, duplicates and hours saved.

## Quickstart (zero keys)

```bash
python3 -m venv venv
venv/bin/pip install -r requirements.txt
venv/bin/python run.py
xdg-open out/agency_demo/console.html      # or: open ...
```

The demo uses 20 public European software companies (plus 3 deliberate duplicates) as pretend accounts for an example
client called `[Client]`, an EU security-compliance vendor. Notes on the list: [data/README.md](data/README.md).
Flow diagram: [docs/flow.md](docs/flow.md).

`python run.py` is shorthand for `gtm-kit batch --client agency_demo`. Extra options pass through
(`--limit 5`, `--no-llm`, `--live`). Other commands work too: `python run.py report`, `python run.py serve`.

## Going live

1. `cp .env.example .env` and fill only what you need.
2. A free LLM key: `GEMINI_API_KEY`, `GROQ_API_KEY` or `OPENROUTER_API_KEY` (free `:free` models only), then set
   `LLM_PROVIDER` to `gemini`, `groq` or `openrouter`.
3. `SLACK_WEBHOOK_URL` for the daily alert, `HUBSPOT_TOKEN` for company updates (properties must exist in HubSpot).
4. Remove `mock` from `enrichment.providers` in the config, then run with `--live`.

How to get each key: gtm-kit's `docs/INTEGRATIONS.md`.

## Onboard a new client in 15 minutes

1. `python run.py new-client acme` creates `configs/acme.json` from the template.
2. Edit it: seller, the client's problems and spec, industries and points, scoring, routing, careers keywords.
3. Save the client's domains as `data/acme_accounts.csv` (a `domain` column).
4. `python run.py --client acme` (dry-run).
5. Open `out/acme/console.html`, check the ranking and briefs, adjust weights, re-run.

## The weekly feedback loop

1. Log what happened to each account: `python run.py outcome --client acme --domain example.com --stage meeting`
   (or import a CSV with `outcomes-import`).
2. `python run.py report --client acme` shows which reasons actually led to replies and meetings.
3. Review the suggested weights (`configs/acme.suggested.json`, never applied automatically) and copy over what you agree with.

`python run.py simulate-outcomes` fills in clearly labelled fake outcomes to show the Feedback view.

## Dashboard views

Open `out/<client>/console.html`. Keys 1 to 6 switch views; Space plays the run.

| Key | View | What it shows |
|---|---|---|
| 1 | Context | the client's problems, the spec, next steps |
| 2 | Setup | input list with duplicates, scoring rules, enrichment order, outputs, routing |
| 3 | Run | replay of the real run: dedupe, fetches, hiring checks, scoring, briefs |
| 4 | Call list | ranked accounts with owner, hiring signal, brief status; filters and sorting |
| 5 | Briefs | one card per brief with its check result and a Copy email button |
| 6 | Feedback | funnel, verdict per reason, suggested weights (once outcomes exist) |

## Optional: n8n

gtm-kit ships ready-made n8n workflows (batch trigger, inbound lead webhook) in its `workflows/n8n` folder. Import them
from there; they are not copied here.

## How this repo relates to gtm-kit

This repo is the product layer: configs, demo data and the `run.py` wrapper. gtm-kit is the engine, pinned in
`requirements.txt` to a specific commit. Engine bugs and new features go to gtm-kit; bump the pin here when you want them.
