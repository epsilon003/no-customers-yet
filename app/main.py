from fastapi import FastAPI, Request

from app.telemetry import sentry, datadog, posthog, otel
from app.routers import waitlist, health, internal_analytics
from feature_flags.flags import flag_client
from customer_success.workspace import CustomerSuccessWorkspace
from incident_response.support_agent import AISupportAgent

# --- Wire up observability before a single user exists ---
sentry.init()
datadog.init()
otel.init()
analytics = posthog.Client()

# --- Wire up "growth" infra before a single customer exists ---
cs_workspace = CustomerSuccessWorkspace()
support_agent = AISupportAgent(workspace=cs_workspace)

app = FastAPI(title="no-customers-yet", version="0.0.1-larp")

app.include_router(health.router)
app.include_router(waitlist.router)
app.include_router(internal_analytics.router)


@app.middleware("http")
async def track_everything(request: Request, call_next):
    """Every request gets logged 4 separate times to 4 separate tools."""
    analytics.capture(event="request_received", path=request.url.path)
    datadog.increment("http.requests")
    with otel.span("http.request"):
        response = await call_next(request)
    sentry.breadcrumb(f"{request.method} {request.url.path} -> {response.status_code}")
    return response


@app.get("/")
def root():
    flags = flag_client.all_flags()
    return {
        "status": "pre-revenue",
        "customers": 0,
        "infrastructure_vendors": 9,
        "active_flags": flags,
        "support_agent_status": support_agent.status(),
    }
