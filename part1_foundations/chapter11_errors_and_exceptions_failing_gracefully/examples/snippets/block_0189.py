"""Calculator v1: validation, a custom error, and a report at the end."""
import math


class CalculatorError(Exception):
    """Raised when a calculation cannot be performed."""


def parse_number(text):
    """Convert text to a finite float, or raise CalculatorError."""
    cleaned = text.strip()
    if not cleaned:
        raise CalculatorError("empty input")
    try:
        value = float(cleaned)
    except ValueError:
        raise CalculatorError(f"{cleaned!r} is not a number") from None
    if not math.isfinite(value):
        raise CalculatorError(f"{cleaned!r} is not a finite number")
    return value


def divide(a, b):
    if b == 0:
        raise CalculatorError("cannot divide by zero")
    return a / b


def run(inputs):
    """Process a list of (a_text, b_text) pairs; return (results, errors)."""
    results = []
    errors = []
    for a_text, b_text in inputs:
        try:
            a = parse_number(a_text)
            b = parse_number(b_text)
            results.append({
                "inputs": (a_text, b_text),
                "sum": a + b,
                "difference": a - b,
                "product": a * b,
                "quotient": divide(a, b),
            })
        except CalculatorError as err:
            errors.append({"inputs": (a_text, b_text), "error": str(err)})
    return results, errors


def main():
    inputs = [
        ("7", "2"),
        ("2.5", "0.5"),
        ("7", "0"),
        ("abc", "2"),
        ("", "5"),
        ("1e999", "1"),
    ]
    results, errors = run(inputs)

    for r in results:
        a, b = r["inputs"]
        print(f"{a} / {b}: sum={r['sum']:.2f} quotient={r['quotient']:.2f}")
    for e in errors:
        a, b = e["inputs"]
        print(f"{a} / {b}: ERROR {e['error']}")

    print(f"summary: {len(results)} ok, {len(errors)} errors")


if __name__ == "__main__":
    main()
