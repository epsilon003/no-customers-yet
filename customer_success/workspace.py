class CustomerSuccessWorkspace:
    def __init__(self):
        self.accounts = []  # always empty
        self.health_scores = {}  # always empty
        self.churn_risk_model_status = "trained on synthetic data (no real customers existed to learn from)"

    def add_account(self, name: str):
        self.accounts.append(name)

    def compute_nps(self):
        if not self.accounts:
            return {"nps": None, "reason": "no one to ask"}
        return {"nps": 100}  # would be, hypothetically, very good

    def upcoming_qbrs(self):
        return []  # there has never been a QBR
