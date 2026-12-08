import json


class Response:
    """A minimal stand-in for an HTTP response."""

    def __init__(self, status, body, headers=None):
        self.status = status
        self.body = body
        self.headers = headers or {}

    def json(self):
        return json.loads(self.body)


class FakeAPI:
    """An in-memory service that mimics an HTTP endpoint."""

    def __init__(self, items, page_size=2, fail_first=0, api_key=None):
        self.items = list(items)
        self.page_size = page_size
        self.fail_first = fail_first          # number of 500s to emit first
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
