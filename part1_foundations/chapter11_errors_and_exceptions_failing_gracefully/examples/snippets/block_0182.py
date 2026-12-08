# Wrong: the bug becomes invisible
try:
    process(record)
except Exception:
    pass

# Right: the failure is visible, and the run continues
failures = []
for record in records:
    try:
        process(record)
    except ValueError as err:
        failures.append({"record": record, "error": str(err)})
print(f"{len(failures)} of {len(records)} records failed")
