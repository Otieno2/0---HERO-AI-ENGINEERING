import time


class APIError(Exception):
    def __init__(self, status, message):
        super().__init__(f"{status}: {message}")
        self.status = status


class Client:
    """Wraps a service with auth, retries and exponential backoff."""

    RETRYABLE = {429, 500, 502, 503, 504}

    def __init__(self, api, api_key=None, attempts=3, base_delay=0.5, sleep=time.sleep):
        self.api = api
        self.attempts = attempts
        self.base_delay = base_delay
        self.sleep = sleep
        self.headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}

    def get(self, path, params=None):
        delay = self.base_delay
        last = None
        for attempt in range(1, self.attempts + 1):
            resp = self.api.request("GET", path, params=params, headers=self.headers)
            if resp.status == 200:
                return resp.json()
            if resp.status in self.RETRYABLE:
                last = resp
                if attempt < self.attempts:
                    self.sleep(delay)
                    delay = delay * 2
                continue
            raise APIError(resp.status, resp.json().get("error", "error"))
        raise APIError(last.status, "retries exhausted")
