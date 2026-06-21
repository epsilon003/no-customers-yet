from customer_success.workspace import CustomerSuccessWorkspace


class AISupportAgent:
    def __init__(self, workspace: CustomerSuccessWorkspace):
        self.workspace = workspace
        self.tickets_handled = 0
        self.uptime_pct = 100.0  # easy, when nothing ever calls you

    def status(self):
        return {
            "online": True,
            "tickets_handled_lifetime": self.tickets_handled,
            "average_response_time": "N/A (no tickets)",
            "model": "fine-tuned on a knowledge base with one article: 'How to join the waitlist'",
        }

    def handle_ticket(self, message: str):
        self.tickets_handled += 1
        return {"response": "Thanks for reaching out! ...this has never happened before. Escalating to founder."}
