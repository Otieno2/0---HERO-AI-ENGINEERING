'''apilab.py - a client and a fake provider, so the API layer can be measured offline.

Run: python apilab.py
No network, no API key: the provider is a local HTTP server on an ephemeral port.
'''
from __future__ import annotations

import json
import random
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import httpx

# ----------------------------------------------------------------- the fake provider
STATE = {"calls": [], "in_flight": 0, "work": 0, "dedupe": {}, "fail_count": {},
         "lock": threading.Lock()}


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        pass

    def _send_json(self, code, obj, extra=None):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        for key, value in (extra or {}).items():
            self.send_header(key, value)
        self.end_headers()
        try:
            self.wfile.write(body)
        except BrokenPipeError:
            pass                                   # the client gave up before we answered

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        payload = json.loads(self.rfile.read(length) or b"{}")
        scenario = payload.get("scenario", "ok")
        key = payload.get("idempotency_key")
        with STATE["lock"]:
            STATE["calls"].append(scenario)
            STATE["in_flight"] += 1
        try:
            if scenario == "fail_twice":
                with STATE["lock"]:
                    n = STATE["fail_count"].get("fail_twice", 0)
                    STATE["fail_count"]["fail_twice"] = n + 1
                if n < 2:
                    return self._send_json(500, {"error": {"message": "upstream flaked"}})
                return self._send_json(200, self._completion())

            if scenario == "rate_limited":
                return self._send_json(429, {"error": {"message": "slow down"}},
                                       {"Retry-After": "1"})

            if scenario == "bad_request":
                return self._send_json(400, {"error": {"message": "max_tokens must be > 0"}})
            if scenario == "unauthorized":
                return self._send_json(401, {"error": {"message": "invalid api key"}})
            if scenario == "forbidden":
                return self._send_json(403, {"error": {"message": "model not enabled for this key"}})
            if scenario == "too_large":
                return self._send_json(413, {"error": {"message": "prompt exceeds context window"}})

            if scenario == "stream":
                return self._stream(text="The keeper climbed the stair.")

            if scenario == "stream_fail":
                return self._stream(text="The keeper climbed the stair.", fail_after=2)

            if scenario == "limit3":
                time.sleep(0.05)
                if STATE["in_flight"] > 3:
                    return self._send_json(429, {"error": {"message": "too many concurrent"}},
                                           {"Retry-After": "0"})
                return self._send_json(200, self._completion())

            if scenario == "slow":
                with STATE["lock"]:
                    if key is None or key not in STATE["dedupe"]:
                        STATE["work"] += 1
                        STATE["dedupe"][key] = True
                    first = STATE["fail_count"].get("slow", 0) == 0
                    STATE["fail_count"]["slow"] = 1
                if first:
                    time.sleep(0.4)                # completes after the client has given up
                return self._send_json(200, self._completion())

            return self._send_json(200, self._completion())
        finally:
            with STATE["lock"]:
                STATE["in_flight"] -= 1

    def _completion(self):
        return {"id": "chatcmpl-1",
                "choices": [{"message": {"role": "assistant", "content": '{"ok":true}'},
                             "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 41, "completion_tokens": 9}}

    def _stream(self, text, fail_after=None):
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Connection", "close")
        self.end_headers()
        for index, word in enumerate(text.split()):
            if fail_after is not None and index == fail_after:
                self.wfile.write(b'data: {"error":{"message":"upstream disconnected"}}\n\n')
                self.wfile.flush()
                self.close_connection = True
                return
            frame = {"choices": [{"delta": {"content": word + " "}}]}
            self.wfile.write(f"data: {json.dumps(frame)}\n\n".encode())
            self.wfile.flush()
            time.sleep(0.05)
        self.wfile.write(b'data: {"choices":[{"delta":{},"finish_reason":"stop"}],'
                         b'"usage":{"prompt_tokens":41,"completion_tokens":7}}\n\n')
        self.wfile.write(b"data: [DONE]\n\n")
        self.wfile.flush()
        self.close_connection = True


def start_server():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}/v1/chat/completions"


# ----------------------------------------------------------------- the client
RETRYABLE = {408, 409, 425, 429, 500, 502, 503, 504}
FATAL = {400, 401, 403, 404, 413, 422}


class ProviderError(Exception):
    def __init__(self, status, message, retryable):
        super().__init__(f"{status}: {message}")
        self.status, self.message, self.retryable = status, message, retryable


class StreamAborted(Exception):
    def __init__(self, partial):
        super().__init__(f"stream aborted after {len(partial)} characters")
        self.partial = partial


class Client:
    def __init__(self, base_url, api_key="test-key", base_delay=0.1, cap=4.0,
                 max_attempts=4, timeout=2.0, jitter=False):
        self.base_url = base_url
        self.api_key = api_key
        self.base_delay = base_delay
        self.cap = cap
        self.max_attempts = max_attempts
        self.timeout = timeout
        self.jitter = jitter
        self.log = []

    def _delay(self, attempt, retry_after):
        if retry_after is not None:
            delay = float(retry_after)
        else:
            delay = min(self.cap, self.base_delay * 2 ** (attempt - 1))
            if self.jitter:
                delay *= random.uniform(0.5, 1.0)
        return delay

    def chat(self, scenario="ok", *, idempotency_key=None):
        for attempt in range(1, self.max_attempts + 1):
            started = time.monotonic()
            try:
                response = httpx.post(
                    self.base_url,
                    json={"scenario": scenario, "idempotency_key": idempotency_key},
                    headers={"Authorization": f"Bearer {self.api_key}",
                             "Idempotency-Key": idempotency_key or ""},
                    timeout=self.timeout,
                )
            except httpx.TimeoutException:
                self.log.append({"attempt": attempt, "status": "timeout",
                                 "seconds": time.monotonic() - started, "usage": None})
                if attempt == self.max_attempts:
                    raise
                time.sleep(self._delay(attempt, None))
                continue

            if response.status_code == 200:
                body = response.json()
                self.log.append({"attempt": attempt, "status": 200,
                                 "seconds": time.monotonic() - started,
                                 "usage": body.get("usage")})
                return body

            error = response.json().get("error", {})
            code = response.status_code
            if code in FATAL:
                raise ProviderError(code, error.get("message", ""), retryable=False)
            if code in RETRYABLE:
                self.log.append({"attempt": attempt, "status": code,
                                 "seconds": time.monotonic() - started, "usage": None})
                if attempt == self.max_attempts:
                    raise ProviderError(code, error.get("message", ""), retryable=True)
                time.sleep(self._delay(attempt, response.headers.get("Retry-After")))
                continue
            raise ProviderError(code, error.get("message", ""), retryable=False)

        raise RuntimeError("unreachable")

    def stream(self, scenario="stream"):
        started = time.monotonic()
        first_token = None
        parts = []
        usage = None
        with httpx.stream("POST", self.base_url, json={"scenario": scenario},
                          headers={"Authorization": f"Bearer {self.api_key}"},
                          timeout=5.0) as response:
            for line in response.iter_lines():
                if not line.startswith("data: "):
                    continue
                payload = line[6:]
                if payload == "[DONE]":
                    break
                frame = json.loads(payload)
                if "error" in frame:
                    raise StreamAborted("".join(parts))
                piece = frame["choices"][0]["delta"].get("content")
                if piece:
                    if first_token is None:
                        first_token = time.monotonic() - started
                    parts.append(piece)
                if "usage" in frame:
                    usage = frame["usage"]
        return {"text": "".join(parts), "ttft": first_token,
                "total": time.monotonic() - started, "usage": usage}


# ----------------------------------------------------------------- the measurements
if __name__ == "__main__":
    server, url = start_server()
    client = Client(url)
    print("fake provider listening on an ephemeral port\n")

    print("-- error taxonomy as implemented --")
    for code in sorted(FATAL):
        print(f"  {code}  do not retry")
    for code in sorted(RETRYABLE):
        print(f"  {code}  retry with backoff")

    print("\n-- 1. 500 twice, then 200 --")
    body, attempts = None, len(client.log)
    started = time.monotonic()
    body = client.chat("fail_twice")
    elapsed = time.monotonic() - started
    print(f"  attempts {len(client.log) - attempts}  elapsed {elapsed:.2f}s  "
          f"content {body['choices'][0]['message']['content']}")

    print("\n-- 2. 429 with Retry-After: 1 --")
    started = time.monotonic()
    try:
        Client(url, max_attempts=2).chat("rate_limited")
    except ProviderError as error:
        print(f"  status {error.status} retryable={error.retryable}  "
              f"raised after {time.monotonic() - started:.2f}s (the header was obeyed, not the backoff)")

    print("\n-- 3. errors that must not be retried --")
    for scenario, label in [("bad_request", "400"), ("unauthorized", "401"),
                            ("forbidden", "403"), ("too_large", "413")]:
        before = STATE["calls"].count(scenario)
        try:
            Client(url).chat(scenario)
        except ProviderError as error:
            print(f"  {label}: {error}  server saw {STATE['calls'].count(scenario) - before} request(s)")

    print("\n-- 4. streaming --")
    result = client.stream("stream")
    print(f"  ttft {result['ttft']:.3f}s  total {result['total']:.3f}s  text {result['text']!r}")
    print(f"  usage arrived in the final frame: {result['usage']}")

    print("\n-- 5. a stream that fails after two frames --")
    try:
        client.stream("stream_fail")
    except StreamAborted as error:
        print(f"  {error}  partial {error.partial!r}")

    print("\n-- 6. concurrency against a three-slot provider --")
    def worker(semaphore, results):
        try:
            if semaphore is not None:
                with semaphore:
                    results.append(Client(url, base_delay=0.01, max_attempts=2).chat("limit3"))
            else:
                results.append(Client(url, base_delay=0.01, max_attempts=2).chat("limit3"))
        except Exception:
            results.append(None)

    for label, semaphore in [("unbounded", None), ("semaphore(3)", threading.Semaphore(3))]:
        STATE["calls"] = []
        results = []
        threads = [threading.Thread(target=worker, args=(semaphore, results)) for _ in range(12)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        print(f"  {label:<13} requests reaching the server {STATE['calls'].count('limit3'):>2}"
              f"   failed workers {sum(1 for r in results if r is None):>2}")

    print("\n-- 7. client timeout, then retry: how much work happens twice --")
    for key in (None, "req-123"):
        STATE["work"] = 0
        STATE["dedupe"] = {}
        STATE["fail_count"].pop("slow", None)
        try:
            Client(url, timeout=0.15, base_delay=0.05, max_attempts=2).chat(
                "slow", idempotency_key=key)
        except Exception:
            pass
        print(f"  idempotency key {str(key):<9} server-side work units {STATE['work']}")

    server.shutdown()
