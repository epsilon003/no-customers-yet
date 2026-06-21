import logging
from datetime import datetime, timezone

logger = logging.getLogger("posthog-stub")


class Client:
    def __init__(self):
        self._events = []
        logger.info("[posthog] client initialized. Funnels created: 4. Steps completed by real users: 0.")

    def capture(self, event: str, path: str | None = None, **props):
        record = {
            "event": event,
            "path": path,
            "props": props,
            "ts": datetime.now(timezone.utc).isoformat(),
        }
        self._events.append(record)
        return record

    def events_today(self):
        return list(self._events)
