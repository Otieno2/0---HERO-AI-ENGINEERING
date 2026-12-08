"""A resilient client against an in-memory API, plus a small demo."""

import json
import time


class Response:
    def __init__(self, status, body, headers=None):
        self.status = status
        self.body = body
        self.headers = headers or {}

    def json(self):
        return json.loads(self.body)


class FakeAPI:
    def __init__(self, items, page_size=2, fail_first=0, api_key=None):
        self.items = list(items)
        self.page_size = page_size
        self.fail_first = fail_first
        self.api_key = api_key
        self.calls = 0

    def request(self, method, path, params=None, body=None, headers=None):
        params = params or {}
        headers = headers or {}
        self.calls += 1

        if self.api_key is not None:
            if headers.get("Authorization") != f"Bearer {self.api_key}":
                return Response(401, json.dumps({"error": "unauthorized"}))

        if path == "/items" and method == "GET":
            if self.fail_first > 0:
                self.fail_first -= 1
                return Response(500, json.dumps({"error": "temporary failure"}))
            page = int(params.get("page", 1))
            start = (page - 1) * self.page_size
            chunk = self.items[start:start + self.page_size]
            payload = {"page": page, "total": len(self.items), "items": chunk}
            return Response(200, json.dumps(payload),
                            {"Content-Type": "application/json"})

        if path.startswith("/items/") and method == "GET":
            key = path.rsplit("/", 1)[-1]
            for item in self.items:
                if str(item["id"]) == key:
                    return Response(200, json.dumps(item))
            return Response(404, json.dumps({"error": "not found"}))

        return Response(405, json.dumps({"error": "method not allowed"}))


class APIError(Exception):
    def __init__(self, status, message):
        super().__init__(f"{status}: {message}")
        self.status = status


class Client:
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


def fetch_all(client, max_pages=100):
    """Follow pagination and return (items, pages_fetched)."""
    items = []
    for page in range(1, max_pages + 1):
        data = client.get("/items", {"page": page})
        batch = data.get("items", [])
        items.extend(batch)
        if not batch or len(items) >= data.get("total", 0):
            return items, page
    raise APIError(0, f"pagination exceeded {max_pages} pages")


def main():
    items = [{"id": i, "name": f"item-{i}"} for i in range(1, 6)]

    delays = []
    api = FakeAPI(items, page_size=2, fail_first=2, api_key="secret")
    client = Client(api, api_key="secret", attempts=4, sleep=delays.append)

    page1 = client.get("/items", {"page": 1})
    print(f"page 1: {len(page1['items'])} of {page1['total']}")
    print("delays:", delays)

    all_items, pages = fetch_all(client)
    print(f"collected {len(all_items)} items over {pages} pages")

    for bad_path in ["/items/999", "/invalid"]:
        try:
            client.get(bad_path)
        except APIError as err:
            print("handled:", err)

    unauth = Client(FakeAPI(items, api_key="secret"), api_key="wrong")
    try:
        unauth.get("/items")
    except APIError as err:
        print("auth:", err)

    flaky = Client(FakeAPI(items, fail_first=9), attempts=2, sleep=delays.append)
    try:
        flaky.get("/items")
    except APIError as err:
        print("exhausted:", err)

    print("total api calls:", api.calls)


if __name__ == "__main__":
    main()
