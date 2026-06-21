class FlagClient:
    def __init__(self):
        self._flags = {
            "new_onboarding_flow": {"enabled": True, "rollout_pct": 100, "users_affected": 0},
            "ai_support_agent_v2": {"enabled": False, "rollout_pct": 0, "users_affected": 0},
            "dark_mode": {"enabled": True, "rollout_pct": 50, "users_affected": 0},
        }

    def is_enabled(self, flag_name: str) -> bool:
        return self._flags.get(flag_name, {}).get("enabled", False)

    def all_flags(self):
        return self._flags


flag_client = FlagClient()
