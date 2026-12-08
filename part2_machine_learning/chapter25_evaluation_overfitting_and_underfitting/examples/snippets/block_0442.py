# evalkit/report.py
def markdown_table(rows: list[dict]) -> str:
    """One row per model; mean ± sd for each metric; baseline first."""
    metrics = [k for k in rows[0] if not k.endswith("_sd") and k != "model"]
    header = "| model | " + " | ".join(metrics) + " |"
    divider = "|---" * (len(metrics) + 1) + "|"
    lines = [header, divider]
    for row in rows:
        cells = [f"{row[m]:.3f} ± {row[m + '_sd']:.3f}" for m in metrics]
        lines.append("| " + row["model"] + " | " + " | ".join(cells) + " |")
    return "\n".join(lines)
