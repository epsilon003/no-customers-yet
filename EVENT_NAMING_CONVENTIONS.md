# Event Naming Conventions

Ratified by the founder, for the founder, in a Notion doc the founder
wrote alone, to ensure consistency across a codebase with one
developer.

## Format

```
<object>_<verb_past_tense>
```

Examples:
- `waitlist_signup_clicked`
- `waitlist_signup_submitted`
- `confetti_animation_played`
- `founder_self_click_detected`

## Rules

1. Always past tense — an event already happened, even if it happened
   38 times in 4 minutes from one person.
2. Always snake_case. No exceptions. (There has never been an
   exception, because there has never been a second contributor to
   disagree.)
3. Every event must be documented here before shipping. This document
   has 4 entries. The codebase emits 4 events. We are, technically,
   100% compliant.

## Deprecated Events

None yet. We have not lived long enough to deprecate anything.
