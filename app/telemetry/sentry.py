import logging

logger = logging.getLogger("sentry-stub")
_breadcrumbs = []


def init():
    logger.info("[sentry] initialized. DSN: redacted. Errors caught so far: 0 (no users).")


def breadcrumb(message: str):
    _breadcrumbs.append(message)
    if len(_breadcrumbs) > 1000:
        _breadcrumbs.pop(0)


def capture_exception(exc: Exception):
    logger.error(f"[sentry] captured exception: {exc!r} (likely caused by the founder testing in prod)")
