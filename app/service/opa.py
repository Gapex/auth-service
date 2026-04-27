
import requests

OPA_URL = "http://localhost:8181/v1/data/rbac/allow"

class OPAService:
    def check(self, user, path, method):
        try:
            r = requests.post(
                OPA_URL,
                json={
                    "input": {
                        "roles": user.get("roles", []),
                        "path": path,
                        "method": method
                    }
                },
                timeout=3
            )

            if r.status_code != 200:
                raise Exception(f"OPA HTTP error: {r.status_code}, body={r.text}")

            if not r.text:
                raise Exception("OPA returned empty response")

            try:
                data = r.json()
            except ValueError:
                raise Exception(f"OPA did not return JSON: {r.text}")

            return data.get("result", False)

        except requests.RequestException as e:
            raise Exception(f"OPA request failed: {e}")
