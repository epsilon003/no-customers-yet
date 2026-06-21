from fastapi import APIRouter
from pydantic import BaseModel, EmailStr

from app.telemetry import sentry, datadog

router = APIRouter(prefix="/waitlist", tags=["growth"])

_waitlist: list[str] = []
_founder_self_clicks = 0  # see incident_response/INCIDENT_001.md


class WaitlistSignup(BaseModel):
    email: EmailStr


@router.post("/join")
def join_waitlist(signup: WaitlistSignup):
    global _founder_self_clicks

    if signup.email.endswith("@no-customers-yet.com"):
        # the founder's own domain. every. single. time.
        _founder_self_clicks += 1
        sentry.breadcrumb(f"founder self-click #{_founder_self_clicks}")
        datadog.increment("waitlist.founder_self_click")

    if signup.email not in _waitlist:
        _waitlist.append(signup.email)
        datadog.increment("waitlist.signup")

    return {
        "position": _waitlist.index(signup.email) + 1,
        "total_signups": len(_waitlist),
        "founder_self_clicks": _founder_self_clicks,
    }


@router.get("/stats")
def waitlist_stats():
    real_signups = [e for e in _waitlist if not e.endswith("@no-customers-yet.com")]
    return {
        "total_signups": len(_waitlist),
        "real_signups": len(real_signups),
        "founder_self_clicks": _founder_self_clicks,
        "conversion_rate": f"{(len(real_signups) / max(len(_waitlist), 1)) * 100:.1f}%",
    }
