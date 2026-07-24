class BuildHeaders:
    @staticmethod
    def build(token: str | None = None) -> dict[str, str]:
        headers = {
            "Accept": "application/json"
        }

        if token is not None:
            headers["Authorization"] = f"Bearer {token}"

        return headers
