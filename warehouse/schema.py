"""
The Warehouse — a fully modeled star schema, provisioned for a company
with one table that has rows: the waitlist.
"""

SCHEMA = {
    "fact_signups": ["signup_id", "email", "signed_up_at", "is_founder_self_click"],
    "fact_support_tickets": ["ticket_id", "opened_at", "resolved_at", "resolved_by"],  # always empty
    "fact_revenue": ["transaction_id", "amount", "currency", "customer_id"],  # always empty
    "dim_customers": ["customer_id", "name", "plan"],  # always empty
    "dim_dates": ["date_key", "day", "week", "month", "quarter"],  # the only fully populated table
}


def row_counts():
    """Real row counts. Most of this warehouse is structurally optimistic."""
    return {
        "fact_signups": "see waitlist.stats",
        "fact_support_tickets": 0,
        "fact_revenue": 0,
        "dim_customers": 0,
        "dim_dates": "36500 (10 years, pre-populated, just in case)",
    }
