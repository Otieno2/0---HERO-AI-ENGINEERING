'''promptlab.py — render, check, evaluate, report.'''
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field

SLOT = re.compile(r"\{\{(\w+)\}\}")


class MissingSlot(ValueError):
    pass


def render(template: str, **values) -> str:
    '''Fill {{slots}} and refuse to produce a half-substituted prompt.'''
    def sub(m):
        key = m.group(1)
        if key not in values:
            raise MissingSlot(f"no value for {key!r}")
        return str(values[key])

    out = SLOT.sub(sub, template)
    left = SLOT.findall(out)              # a value that itself contains {{...}}
    if left:
        raise MissingSlot(f"a substituted value contains unfilled slots: {left}")
    return out


def is_json(text: str):
    try:
        return True, json.loads(text)
    except json.JSONDecodeError as e:
        return False, f"not JSON: {e.msg} (line {e.lineno}, column {e.colno})"


def starts_with_brace(text: str):
    return text.lstrip().startswith("{"), "response begins with something other than {"


def has_keys(obj, keys):
    if not isinstance(obj, dict):
        return False, f"expected a JSON object, got {type(obj).__name__}"
    missing = [k for k in keys if k not in obj]
    return not missing, f"missing keys: {missing}"


def one_of(obj, key, allowed):
    value = obj.get(key)
    return value in allowed, f"{key}={value!r} is not one of {sorted(allowed)}"


def at_most_words(obj, key, limit):
    n = len(str(obj.get(key, "")).split())
    return n <= limit, f"{key} has {n} words, limit {limit}"


FIELDS = ("issue", "urgency", "summary", "quote")


def shape(text, case):
    '''Transport, then structure, then bounds. First failure wins.'''
    ok, obj = is_json(text)
    if not ok:
        return False, obj
    for passed, detail in (
        starts_with_brace(text),
        has_keys(obj, FIELDS),
        one_of(obj, "issue", {"billing", "delivery", "account", "other"}),
        one_of(obj, "urgency", {"low", "normal", "high"}),
        at_most_words(obj, "summary", 25),
    ):
        if not passed:
            return False, detail
    return True, "shape ok"


def quotes_verbatim(text, case):
    '''The quote must appear in the input. This is a grounding check.'''
    ok, obj = is_json(text)
    if not ok:
        return False, "nothing to inspect"
    quote = str(obj.get("quote", ""))
    return bool(quote) and quote in case.inputs["ticket"], \
        f"quote not found in the ticket: {quote[:40]!r}"


@dataclass
class Case:
    id: str
    inputs: dict
    checks: list = field(default_factory=list)


def evaluate(suite, template, model):
    rows = []
    for case in suite:
        prompt = render(template, **case.inputs)
        text = model(prompt, case.id)
        results = [(fn.__name__, *fn(text, case)) for fn in case.checks]
        rows.append({"id": case.id, "prompt": prompt, "output": text,
                     "results": results,
                     "passed": all(ok for _, ok, _ in results)})
    return rows


def report(rows, label):
    passed = sum(r["passed"] for r in rows)
    print(f"{label}: {passed}/{len(rows)} cases pass")
    for r in rows:
        failed = [name for name, ok, _ in r["results"] if not ok]
        print(f"  {r['id']:>10}  {'PASS' if r['passed'] else 'FAIL'}"
              + (f"  failed: {failed}" if failed else ""))


V1 = "Summarise this support ticket as JSON.\n\n{{ticket}}"

V2 = '''You convert one customer support ticket into one JSON object.

Return exactly the JSON object and nothing else: no prose before it, no code fences, no explanation after it.

Shape:
{"issue": "<one of: billing|delivery|account|other>",
 "urgency": "<one of: low|normal|high>",
 "summary": "<at most 25 words>",
 "quote": "<the customer's own words that name the problem>"}

Rules:
- If the ticket does not state a problem, use "other" and copy the closest sentence into "quote".
- Copy "quote" verbatim from the ticket. Do not paraphrase it, correct it, or translate it.

TICKET
<<<
{{ticket}}
>>>'''

suite = [
    Case("t01", {"ticket": "I was charged twice for November. Please refund the second charge."},
         [shape, quotes_verbatim]),
    Case("t02", {"ticket": "My parcel was meant to arrive Monday. It is Friday and the tracking page has not moved."},
         [shape, quotes_verbatim]),
    Case("t03", {"ticket": "How do I change the email address on my account?"},
         [shape, quotes_verbatim]),
]

V1_REPLIES = {
    "t01": 'Sure! Here is the JSON:\n```json\n{"issue": "billing", "urgency": "high", '
           '"summary": "Customer was charged twice for November and wants a refund of the second charge.", '
           '"quote": "I was charged twice"}\n```',
    "t02": '{"issue": "delivery", "urgency": "high", "summary": "Parcel due Monday has not arrived '
           'and tracking has not updated since.", "quote": "My parcel was meant to arrive Monday."}',
    "t03": '{"issue": "account", "urgency": "low", "summary": "Customer asks how to change the email '
           'address on the account.", "quote": "change the email address on my account"}',
}

V2_REPLIES = {
    "t01": '{"issue":"billing","urgency":"high","summary":"Customer was charged twice for November and '
           'asks for the second charge to be refunded.","quote":"I was charged twice for November."}',
    "t02": '{"issue":"delivery","urgency":"normal","summary":"Parcel due Monday has not arrived and the '
           'tracking page has not moved since.","quote":"It is Friday and the tracking page has not moved."}',
    "t03": '{"issue":"account","urgency":"low","summary":"Customer asks how to change the email address '
           'on their account.","quote":"How do I change the email address on my account?"}',
}


class ScriptedModel:
    '''A stand-in. Replace __call__ with a real client in Chapter 36.'''

    def __init__(self, replies):
        self.replies = replies
        self.calls = []

    def __call__(self, prompt, case_id):
        self.calls.append((case_id, prompt))
        return self.replies[case_id]


if __name__ == "__main__":
    report(evaluate(suite, V1, ScriptedModel(V1_REPLIES)), "v1 (vague)")
    print()
    report(evaluate(suite, V2, ScriptedModel(V2_REPLIES)), "v2 (contracted)")
    try:
        render(V1, tickett="x")
    except MissingSlot as e:
        print(f"\nrender guard: MissingSlot: {e}")
