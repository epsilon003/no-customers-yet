import logging
import time
from contextlib import contextmanager

logger = logging.getLogger("otel-stub")


def init():
    logger.info("[otel] tracer provider configured. Spans exported to: Grafana (also self-hosted, also unread).")


@contextmanager
def span(name: str):
    start = time.perf_counter()
    try:
        yield
    finally:
        duration_ms = (time.perf_counter() - start) * 1000
        logger.debug(f"[otel] span '{name}' took {duration_ms:.2f}ms (traced, exported, never queried)")
