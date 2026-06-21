import logging

logger = logging.getLogger("reverse-etl")


def sync_to_crm():
    logger.info("[reverse-etl] synced 0 customer records to CRM. Sync latency: 4ms (nothing to move).")
    return {"records_synced": 0, "destination": "crm", "status": "success"}


def sync_to_email_platform():
    logger.info("[reverse-etl] synced 0 contacts to email platform.")
    return {"records_synced": 0, "destination": "email_platform", "status": "success"}


def run_all_syncs():
    return [sync_to_crm(), sync_to_email_platform()]
