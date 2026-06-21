# Incident Response

This document defines our process for detecting, triaging, escalating,
and resolving production incidents. It was written before we had any
incidents, in anticipation of incidents, by the only engineer, who is
also the on-call engineer, who is also the incident commander, who is
also the person who causes the incidents.

## Severity Levels

| Severity | Definition | Example |
|---|---|---|
| SEV1 | Total outage, all users affected | N/A — would require a second user |
| SEV2 | Partial outage, major feature broken | N/A |
| SEV3 | Minor bug, workaround available | N/A |
| SEV4 | Cosmetic issue | The kind we actually have |

## On-Call Rotation

There is no rotation. There is one person. He is always on call,
including during the incident he causes.

## Process

1. Detect the incident (via Sentry, Datadog, OpenTelemetry, or — most
   reliably — noticing your own mouse moved).
2. Open an incident channel.
3. Page yourself.
4. Acknowledge your own page.
5. Resolve the incident by closing the tab you opened 38 times.
6. Write a blameless postmortem about yourself.

## Incident Log

| ID | Date | Severity | Summary | Resolution |
|---|---|---|---|---|

Total incidents involving an actual customer: **0**
Total incidents involving the founder: **0**
