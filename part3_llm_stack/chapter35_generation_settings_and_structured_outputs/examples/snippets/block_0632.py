'''decode_lab.py - decoding policies, measured on a model small enough to read.'''
from __future__ import annotations

import collections
import json
import math
import random
import re

TICKETS = [
    ("I was charged twice for November. Please refund the second charge.", "billing", "high",
     "Customer was charged twice for November and asks for the second charge to be refunded."),
    ("My parcel was meant to arrive Monday. It is Friday and the tracking page has not moved.",
     "delivery", "normal", "Parcel due Monday has not arrived and tracking has not updated."),
    ("How do I change the email address on my account?", "account", "low",
     "Customer asks how to change the email address on the account."),
    ("The invoice shows 1204.75 but the order confirmation said 980.00.", "billing", "high",
     "Invoice total differs from the order confirmation by 224.75."),
    ("The box arrived open and the seal was broken.", "delivery", "high",
     "Parcel arrived with a broken seal and an open box."),
    ("I cannot log in. The reset link says it has expired every time.", "account", "normal",
     "Password reset links expire before the customer can use them."),
    ("Please cancel order AB-99-0042, I ordered the wrong size.", "other", "normal",
     "Customer asks to cancel order AB-99-0042 after ordering the wrong size."),
    ("You sent me two of the same item and I only paid for one.", "delivery", "normal",
     "Two units of the same item were delivered against a single-unit order."),
    ("My card was declined three times and then the order vanished.", "billing", "high",
     "Card was declined three times and the order disappeared from the account."),
    ("Do you ship to Nairobi and how long does it take?", "other", "low",
     "Customer asks whether delivery to Nairobi is offered and how long it takes."),
    ("The refund was promised ten days ago and has not appeared.", "billing", "high",
     "A refund promised ten days ago has not arrived."),
    ("Change the delivery address on my open order please.", "delivery", "normal",
     "Customer asks to change the delivery address on an open order."),
]

RECORDS = [json.dumps({"issue": t[1], "urgency": t[2], "summary": t[3], "quote": t[0]},
                      ensure_ascii=False, separators=(",", ":"))
           for t in (TICKETS[i % 12] for i in range(40))]
CORPUS = "\n".join(RECORDS)
VOCAB = sorted(set(CORPUS) | set('{}",:'))
SEED = '{"issue":"'
ISSUES = {"billing", "delivery", "account", "other"}
URGENCIES = {"low", "normal", "high"}
FIELDS = ["issue", "urgency", "summary", "quote"]


# ---------------------------------------------------------------- the model
def build(records, max_ctx=4):
    tables = {c: collections.defaultdict(collections.Counter) for c in range(max_ctx + 1)}
    for line in records:
        for c in range(max_ctx + 1):
            for i in range(len(line) - c):
                tables[c][line[i:i + c]][line[i + c]] += 1
    return tables


class CharModel:
    '''Backoff n-gram: longest context first, then shorter, then uniform.'''

    def __init__(self, records, max_ctx=4, alpha=0.2):
        self.tables = build(records, max_ctx)
        self.max_ctx = max_ctx
        self.alpha = alpha

    def dist(self, context):
        for c in range(min(self.max_ctx, len(context)), -1, -1):
            key = context[len(context) - c:] if c else ""
            counts = self.tables[c].get(key)
            if counts:
                total = sum(counts.values()) + self.alpha * len(VOCAB)
                return {ch: (counts[ch] + self.alpha) / total for ch in VOCAB}
        return {ch: 1.0 / len(VOCAB) for ch in VOCAB}


# ---------------------------------------------------------------- decoding policies
def pick(dist, rng, temperature=1.0, top_k=None, top_p=None, blocked=()):
    '''Apply temperature, then a truncation rule, then sample one symbol.'''
    items = [(v ** (1 / temperature), k) for k, v in dist.items() if k not in blocked]
    items.sort(reverse=True)
    if top_k:
        items = items[:top_k]
    if top_p:
        kept, cum = [], 0.0
        for weight, k in items:
            kept.append((weight, k))
            cum += dist[k]
            if cum >= top_p:
                break
        items = kept
    return rng.choices([k for _, k in items], weights=[w for w, _ in items], k=1)[0]


def generate(model, rng, temperature=1.0, top_k=None, top_p=None, no_repeat=None,
             max_chars=150, seed=SEED):
    out = list(seed)
    while len(out) < max_chars:
        context = "".join(out)
        blocked = set()
        if no_repeat:
            seen = {context[i:i + no_repeat] for i in range(len(context) - no_repeat + 1)}
            tail = context[-(no_repeat - 1):] if no_repeat > 1 else ""
            blocked = {ch for ch in VOCAB if (tail + ch) in seen}
        out.append(pick(model.dist(context), rng, temperature, top_k, top_p, blocked))
    return "".join(out)


# ---------------------------------------------------------------- the grammar
FORBIDDEN = set('"\\') | {chr(c) for c in range(0x20)}
PIECES = [("lit", '{"issue":"'), ("enum", sorted(ISSUES)), ("lit", '","urgency":"'),
          ("enum", sorted(URGENCIES)), ("lit", '","summary":"'), ("text", 40),
          ("lit", '","quote":"'), ("text", 60), ("lit", '"}')]


def _scan(chunk, piece):
    if piece == len(PIECES):
        return chunk == ""
    kind, spec = PIECES[piece]
    if kind == "lit":
        n = min(len(chunk), len(spec))
        if chunk[:n] != spec[:n]:
            return False
        if len(chunk) < len(spec):
            return True                     # stopped inside the literal: still extendable
        return _scan(chunk[len(spec):], piece + 1)
    if kind == "enum":
        for value in spec:
            n = min(len(chunk), len(value))
            if chunk[:n] != value[:n]:
                continue
            if len(chunk) < len(value):
                return True
            if _scan(chunk[len(value):], piece + 1):
                return True
        return False
    limit = min(len(chunk), spec)
    for take in range(limit, -1, -1):
        if any(ch in FORBIDDEN for ch in chunk[:take]):
            break
        if _scan(chunk[take:], piece + 1):
            return True
    return False


def legal(prefix):
    return _scan(prefix, 0)


def complete(text):
    if not text.endswith("}"):
        return False
    try:
        obj = json.loads(text)
    except json.JSONDecodeError:
        return False
    return set(obj) == set(FIELDS) and obj["issue"] in ISSUES and obj["urgency"] in URGENCIES


def generate_constrained(model, rng, temperature=1.0, max_steps=300, seed=SEED):
    out = list(seed)
    for _ in range(max_steps):
        if complete("".join(out)):
            break
        context = "".join(out)
        dist = model.dist(context)
        allowed = {k: v for k, v in dist.items() if legal(context + k)}
        if not allowed:
            break                            # dead end: the grammar has no continuation
        out.append(pick(allowed, rng, temperature))
    return "".join(out)


# ---------------------------------------------------------------- measurement
def diagnose(text):
    try:
        obj = json.loads(text)
    except json.JSONDecodeError:
        return "truncated" if not text.rstrip().endswith("}") else "unparseable"
    if not isinstance(obj, dict):
        return "not an object"
    missing = [k for k in FIELDS if k not in obj]
    if missing:
        return f"missing {missing}"
    if obj["issue"] not in ISSUES:
        return "bad issue"
    if obj["urgency"] not in URGENCIES:
        return "bad urgency"
    return None


def grounded(text):
    try:
        quote = json.loads(text).get("quote", "")
    except json.JSONDecodeError:
        return False
    return bool(quote) and any(quote in t[0] for t in TICKETS)


def coerce(text):
    '''What people build when they decide the model "just needs help" with format.'''
    obj = {}
    for key in FIELDS:
        found = re.search('"%s":"([^"]*)' % key, text)
        obj[key] = found.group(1) if found else ""
    obj["issue"] = obj["issue"] if obj["issue"] in ISSUES else "other"
    obj["urgency"] = obj["urgency"] if obj["urgency"] in URGENCIES else "normal"
    return json.dumps(obj)


def distinct_ratio(text, n=4):
    grams = [text[i:i + n] for i in range(len(text) - n + 1)]
    return len(set(grams)) / len(grams) if grams else 0.0


if __name__ == "__main__":
    model = CharModel(RECORDS, max_ctx=4)
    N = 40
    print(f"corpus {len(CORPUS)} chars, {len(VOCAB)} symbols, {len(RECORDS)} records")
    print(f"order-5 model: {len(model.tables[4])} four-character contexts\n")

    print("-- unconstrained, one attempt, 150-character budget --")
    for T in (0.2, 0.5, 1.0, 1.5):
        rng = random.Random(11)
        outs = [generate(model, rng, temperature=T) for _ in range(N)]
        print(f"  T={T:<4} schema-valid {sum(1 for o in outs if diagnose(o) is None):>2}/{N}")

    rng = random.Random(11)
    outs = [generate(model, rng) for _ in range(N)]
    retried, chars = 0, 0
    for _ in range(N):
        for _attempt in range(3):
            candidate = generate(model, rng)
            chars += len(candidate)
            if diagnose(candidate) is None:
                retried += 1
                break
    coerced = [coerce(o) for o in outs]
    rng = random.Random(11)
    constrained = [generate_constrained(model, rng) for _ in range(N)]

    print("\n-- three ways to get a usable object, 40 cases each --")
    print(f"  {'approach':<18}{'valid':>10}{'grounded':>11}{'chars/case':>12}")
    print(f"  {'retry, max 3':<18}{retried:>7}/{N}{sum(1 for o in outs if grounded(o)):>11}"
          f"{chars/N:>12.0f}")
    print(f"  {'regex coercion':<18}{sum(1 for o in coerced if diagnose(o) is None):>7}/{N}"
          f"{sum(1 for o in coerced if grounded(o)):>11}{sum(len(o) for o in outs)/N:>12.0f}")
    print(f"  {'grammar-masked':<18}{sum(1 for o in constrained if diagnose(o) is None):>7}/{N}"
          f"{sum(1 for o in constrained if grounded(o)):>11}"
          f"{sum(len(o) for o in constrained)/N:>12.0f}")

    rng = random.Random(11)
    sizes, forced, steps = [], 0, 0
    for _ in range(N):
        out = list(SEED)
        for _step in range(300):
            if complete("".join(out)):
                break
            context = "".join(out)
            dist = model.dist(context)
            allowed = [k for k in dist if legal(context + k)]
            if not allowed:
                break
            sizes.append(len(allowed))
            forced += len(allowed) == 1
            steps += 1
            out.append(pick({k: dist[k] for k in allowed}, rng))
    print(f"\n-- how much freedom the grammar leaves ({steps} steps, {N} generations) --")
    print(f"  mean legal continuations per step {sum(sizes)/len(sizes):.2f} of {len(VOCAB)}")
    print(f"  steps with exactly one legal continuation {forced} ({forced/steps*100:.1f}%)")

    print("\n-- same seed, different settings (20 samples each) --")
    for label, kwargs in [("greedy T=0.05", dict(temperature=0.05)),
                          ("top_k=5", dict(top_k=5)),
                          ("top_k=40", dict(top_k=40)),
                          ("top_p=0.90", dict(top_p=0.90)),
                          ("top_p=0.90 + no-repeat-4", dict(top_p=0.90, no_repeat=4))]:
        rng = random.Random(11)
        outs = [generate(model, rng, **kwargs) for _ in range(20)]
        print(f"  {label:<26} distinct-4gram {sum(distinct_ratio(o) for o in outs)/20:.3f}")

    dist = model.dist('{"issue":"billing","urgency":"high","summary":"Cu')
    ordered = sorted(dist.values(), reverse=True)
    print("\n-- where the mass sits at one context --")
    for p in (0.90, 0.95, 0.99):
        cum, n = 0.0, 0
        for value in ordered:
            cum += value
            n += 1
            if cum >= p:
                break
        print(f"  top_p={p}: {n} of {len(ordered)} symbols retained")
    print(f"  top_k=1 covers {ordered[0]*100:.1f}% of the mass; top_k=5 {sum(ordered[:5])*100:.1f}%;"
          f" top_k=20 {sum(ordered[:20])*100:.1f}%")

    entropy = {}
    for T in (0.2, 0.5, 1.0, 1.5):
        weights = {k: v ** (1 / T) for k, v in dist.items()}
        z = sum(weights.values())
        entropy[T] = -sum((w / z) * math.log(w / z) for w in weights.values())
    print("\n-- entropy of that same distribution, after temperature --")
    for T, H in entropy.items():
        print(f"  T={T:<4} {H:.3f} nats   (uniform over {len(VOCAB)} = {math.log(len(VOCAB)):.3f})")
