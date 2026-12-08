from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from urllib.parse import urlsplit


MAX_BODY_BYTES = 1_000_000


class DemoHandler(BaseHTTPRequestHandler):
    """Handle two demonstration routes without a third-party framework."""

    server_version = "HeroHTTPDemo/1.0"

    def _send_json(self, status: int, payload: dict) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        path = urlsplit(self.path).path

        if path == "/health":
            self._send_json(200, {"status": "ok", "service": "hero-http-demo"})
            return

        self._send_json(404, {"error": "not_found", "path": path})

    def do_POST(self) -> None:
        path = urlsplit(self.path).path

        if path != "/echo":
            self._send_json(404, {"error": "not_found", "path": path})
            return

        raw_length = self.headers.get("Content-Length")
        if raw_length is None:
            self._send_json(411, {"error": "content_length_required"})
            return

        try:
            body_length = int(raw_length)
        except ValueError:
            self._send_json(400, {"error": "invalid_content_length"})
            return

        if body_length < 0:
            self._send_json(400, {"error": "invalid_content_length"})
            return

        if body_length > MAX_BODY_BYTES:
            self._send_json(413, {"error": "request_too_large"})
            return

        if self.headers.get_content_type() != "application/json":
            self._send_json(415, {"error": "application_json_required"})
            return

        raw_body = self.rfile.read(body_length)
        try:
            value = json.loads(raw_body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self._send_json(400, {"error": "invalid_json"})
            return

        if not isinstance(value, dict):
            self._send_json(422, {"error": "json_object_required"})
            return

        self._send_json(200, {"received": value})


def main() -> None:
    address = ("127.0.0.1", 8765)
    server = ThreadingHTTPServer(address, DemoHandler)
    print(f"Demo server listening at http://{address[0]}:{address[1]}")
    print("Press Ctrl+C to stop.")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping demo server.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
