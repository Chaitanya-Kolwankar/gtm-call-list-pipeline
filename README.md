# GTM call-list pipeline

> **Hand it a client's list of target companies. Get back today's ranked call list, with a written reason behind every score, a rep assigned to each account, and research plus a first email for the best ones. One command, no API keys needed to try it.**

![Python](https://img.shields.io/badge/python-3.11%2B-3776AB?logo=python&logoColor=white)
![Engine](https://img.shields.io/badge/engine-gtm--kit-6f42c1)
![Zero keys](https://img.shields.io/badge/runs%20with-zero%20API%20keys-orange)
![Dry run](https://img.shields.io/badge/default-dry--run-lightgrey)

This repo is the **product**: client configs, demo data and a one-line runner. The engine underneath is
[gtm-kit](https://github.com/Chaitanya-Kolwankar/gtm-kit).

---

## Who it's for

Agencies and outbound teams that run campaigns for several clients and want the same setup every time:

- 🗂️ **one account table per client**, cleaned and deduped,
- 🎯 **a ranked list with reasons**, so reps know who to call today and why,
- ✍️ **research done before the first call**, not during it.

---

## How it works

```mermaid
flowchart LR
    A["📄 Client's domains<br/>data/client_accounts.csv"] --> B["Clean + dedupe<br/>www, https, paths"]
    B --> C["Check each company<br/>homepage, trust page,<br/>careers page (hiring?)"]
    C --> D[("🗄️ One account table<br/>SQLite, keyed on domain")]
    D --> E["Score + route<br/>a reason for every point,<br/>owner per account"]
    E --> F["Briefs + first email<br/>top N, checked<br/>against the website"]
    F --> G["📦 Outputs<br/>call list · Clay · sequencer<br/>Slack · HubSpot · console"]
    G -.->|reps log outcomes| H["📈 Weekly report<br/>which reasons booked meetings"]
    H -.->|suggested weights,<br/>you approve| E
```

### Example: how the demo client scores an account

The demo client is a fictional EU security-compliance vendor. Its rules live in
[configs/agency_demo.json](configs/agency_demo.json), so a new client gets its own rules without code changes.

| Signal | Points | Why it matters to this client |
|---|---|---|
| B2B SaaS selling to bigger customers | +2 | bigger customers ask for security proof |
| Regulated industry instead: fintech, insurtech, health, automotive | +3 | DORA, NIS2 / GDPR or TISAX pressure passed down to vendors |
| No public trust/security page yet | +3 | likely needs a certificate to win bigger deals |
| Hiring for security/compliance roles (careers page) | +5 | they're building the function right now |
| DACH (core market) / other European country | +2 / +1 | where the client sells |
| Homepage blocked | −1 | less data to go on |

Routing in the demo sends DACH accounts to one rep and the rest of Europe to another.

---

## What you get each run

Everything lands in `out/<client>/`:

| Output | What it's for |
|---|---|
| 📋 `call_list_<date>.csv` | the day's ranked list: score, reasons, owner, hiring signal, brief status |
| 📝 `briefs/*.md` | research and a first email for the top N, checked against the source text, with a "needs review" flag |
| 🧩 `clay_import.csv`, `sequencer_import.csv` | import files for Clay and your sequencer. Nothing is sent |
| 💬 `payloads/*.json` | the exact Slack alert and HubSpot update. Dry-run by default; they only go out with `--live` |
| 🖥️ `console.html` | the dashboard: one offline file, no network calls |
| 📈 `metrics.json` | coverage, duplicates, time per account, hours saved |

---

## Quickstart (zero keys)

```bash
python3 -m venv venv
venv/bin/pip install -r requirements.txt
venv/bin/python run.py
xdg-open out/agency_demo/console.html      # or: open ... on macOS
```

The demo uses 20 public European software companies (plus 3 deliberate duplicates) as pretend accounts for the example
client. Notes on how the list was chosen: [data/README.md](data/README.md).

`python run.py` is shorthand for `gtm-kit batch --client agency_demo`. Extra options pass through
(`--limit 5`, `--no-llm`, `--live`), and so do the other gtm-kit commands: `python run.py report`, `python run.py serve`,
`python run.py inbound --lead '{...}'`.

---

## Onboard a new client in 15 minutes

```mermaid
flowchart LR
    A["python run.py<br/>new-client acme"] --> B["Edit configs/acme.json<br/>seller, problems,<br/>industries, weights,<br/>routing, careers keywords"]
    B --> C["Save domains as<br/>data/acme_accounts.csv"]
    C --> D["python run.py<br/>--client acme<br/>(dry-run)"]
    D --> E["Open the console,<br/>check ranking + briefs,<br/>adjust, re-run"]
```

1. `python run.py new-client acme` creates `configs/acme.json` from the template.
2. Edit it: seller, the client's problems and spec, industries and points, scoring, routing, careers keywords.
3. Save the client's domains as `data/acme_accounts.csv` (a `domain` column).
4. `python run.py --client acme` (dry-run).
5. Open `out/acme/console.html`, check the ranking and briefs, adjust weights, re-run.

---

## The weekly feedback loop

```mermaid
flowchart LR
    A["Reps work<br/>the call list"] --> B["Log outcomes<br/>python run.py outcome<br/>or outcomes-import"]
    B --> C["python run.py report --apply<br/>lift per reason"]
    C --> D["configs/acme.suggested.json<br/>never applied automatically"]
    D -->|you copy what you agree with| E["configs/acme.json"]
    E --> A
```

1. Log what happened to each account:
   `python run.py outcome --client acme --domain example.com --stage meeting` (or import a CSV with `outcomes-import`).
2. `python run.py report --client acme` shows which reasons actually led to replies and meetings.
3. Add `--apply` to write the suggested weights to `configs/acme.suggested.json` (the main config is never touched).
   Review them and copy over what you agree with.

`python run.py simulate-outcomes` fills in clearly labelled fake outcomes to show the Feedback view in a demo.

---

## The dashboard

Open `out/<client>/console.html`. Keys `1` to `6` switch views; `Space` plays the run.

| Key | View | What it shows |
|---|---|---|
| `1` | Context | the client's problems, the spec, next steps |
| `2` | Setup | input list with duplicates, scoring rules, enrichment order, outputs, routing |
| `3` | Run | replay of the real run: dedupe, fetches, hiring checks, scoring, briefs |
| `4` | Call list | ranked accounts with owner, hiring signal, brief status; filters and sorting |
| `5` | Briefs | one card per brief with its check result and a Copy email button |
| `6` | Feedback | funnel, verdict per reason, suggested weights (once outcomes exist) |

---

## Going live

1. `cp .env.example .env` and fill only what you need.
2. A free LLM key: `GEMINI_API_KEY`, `GROQ_API_KEY` or `OPENROUTER_API_KEY` (free `:free` models only), then set
   `LLM_PROVIDER` to `gemini`, `groq` or `openrouter`.
3. `SLACK_WEBHOOK_URL` for the daily alert, `HUBSPOT_TOKEN` for company updates (the properties must exist in HubSpot).
4. Remove `mock` from `enrichment.providers` in the config, then run with `--live`.

How to get each key: gtm-kit's [docs/INTEGRATIONS.md](https://github.com/Chaitanya-Kolwankar/gtm-kit/blob/master/docs/INTEGRATIONS.md).

**Optional: n8n.** gtm-kit ships ready-made n8n workflows (daily call list, weekly CRM push, inbound speed to lead) in
its [workflows/n8n](https://github.com/Chaitanya-Kolwankar/gtm-kit/tree/master/workflows/n8n) folder. Import them from
there; they aren't copied here.

---

## How this repo relates to gtm-kit

```mermaid
flowchart TB
    subgraph P["gtm-call-list-pipeline (this repo): the product"]
        R[run.py wrapper]
        CF[configs/ per client]
        DT[data/ per client]
    end
    subgraph K["gtm-kit: the engine"]
        EN[ingest · enrich · score · briefs · sinks · console]
    end
    R -->|"pinned in requirements.txt<br/>to one commit"| EN
    CF --> EN
    DT --> EN
```

Engine bugs and new features go to gtm-kit; bump the pin in `requirements.txt` here when you want them.

## Repo layout

```
run.py                    wrapper: `python run.py` == `gtm-kit batch --client agency_demo`; adds `new-client`
configs/agency_demo.json  the demo client's config (seller, story, industries, scoring, routing, sinks)
configs/template.json     starting point for a new client
data/demo_accounts.csv    20 demo domains + 3 deliberate duplicates
data/README.md            how the demo list was chosen
docs/flow.md              the flow diagram on its own
requirements.txt          gtm-kit, pinned to a commit
```
