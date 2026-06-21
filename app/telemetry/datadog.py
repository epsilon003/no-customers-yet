import logging

logger = logging.getLogger("datadog-stub")
_counters = {}


def init():
    logger.info("[datadog] agent connected. Dashboards provisioned: 6. Viewers of those dashboards: 1.")


def increment(metric: str, value: int = 1):
    _counters[metric] = _counters.get(metric, 0) + value


def gauge(metric: str, value: float):
    logger.info(f"[datadog] gauge {metric}={value}")


def get_counters():
    return dict(_counters)
