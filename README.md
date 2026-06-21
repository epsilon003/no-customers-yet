# no-customers-yet

![Screenshot](screenshot.png)

This is a real, runnable FastAPI app. Every tool from the meme is
wired in. None of it is necessary unless your idea takes off

## What's actually here

| Folder | What it pretends to be | What it actually does |
|---|---|---|
| `app/telemetry/sentry.py` | Error tracking | Logs to console, nothing ever throws |
| `app/telemetry/datadog.py` | Metrics & dashboards | In-memory counter dict |
| `app/telemetry/posthog.py` | Product analytics | List that grows by one founder |
| `app/telemetry/otel.py` | Distributed tracing | Times functions, prints to console |
| `warehouse/` | Data warehouse | A schema with 4 empty tables and 1 full one (dates, pre-populated for no reason) |
| `reverse_etl/` | Reverse ETL pipeline | Syncs 0 records to a CRM, successfully |
| `feature_flags/` | Feature flag system | Dict with 3 flags, 0 affected users |
| `customer_success/` | CS workspace | Class with no accounts in it |
| `incident_response/` | Incident process | Empty log |
| `EVENT_NAMING_CONVENTIONS.md` | Governance | 4 rules for 4 events emitted by 1 developer |

## The one real feature

`POST /waitlist/join` — collects an email. That's the whole product.

```bash
uvicorn app.main:app --reload
curl -X POST localhost:8000/waitlist/join -H "Content-Type: application/json" \
  -d '{"email": "someone@example.com"}'
curl localhost:8000/waitlist/stats
```

If you call it 38 times from `@no-customers-yet.com`, you have
correctly reproduced the meme.

## Running it

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Or, with the full ceremony:

```bash
docker-compose up
```

Then visit `/` and admire 9 pieces of infrastructure responding to
a request from, currently, you — the only user this service has
ever had.

## Running the tests

```bash
pip install pytest httpx
pytest -v
```

5 tests. All passing. 0 customers. 0 incidents.

## Roadmap

- [ ] Get a second user
- [ ] Get a second user who isn't the founder's mom
- [ ] Turn off the confetti animation
- [ ] Build the actual product
