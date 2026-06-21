from fastapi import APIRouter

from app.telemetry import datadog

router = APIRouter(prefix="/internal/analytics", tags=["internal"])


@router.get("/weekly-growth")
def weekly_growth():
    counters = datadog.get_counters()
    return {
        "week_over_week_growth": "undefined (division by zero, see prior week: also zero)",
        "raw_counters": counters,
        "north_star_metric": "founder_self_clicks",
        "attendees_at_review_meeting": 1,
    }
