# Flow

```mermaid
flowchart LR
    A[data/demo_accounts.csv<br/>company domains] --> B[gtm-kit batch<br/>normalise, dedupe, fetch, hiring signal]
    B --> C[(SQLite account table<br/>one source of truth)]
    C --> D[score + route<br/>reasons, owner]
    D --> E[briefs + first email<br/>top N, fact-checked]
    E --> F[Outputs in out/client/<br/>call list, Clay, sequencer, console.html, Slack/HubSpot payloads]
    F -.->|outcomes log| G[feedback report<br/>suggested weights]
    G -.-> D
```

This repo holds the product and configs; the engine is [gtm-kit](https://github.com/Chaitanya-Kolwankar/gtm-kit).
