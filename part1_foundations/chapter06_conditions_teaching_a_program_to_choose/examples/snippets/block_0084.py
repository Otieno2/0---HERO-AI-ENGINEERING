def classify(score):
    if score >= 70:
        band = "A"
    elif score >= 60:
        band = "B"
    elif score >= 50:
        band = "C"
    elif score >= 40:
        band = "D"
    else:
        band = "F"
    return band


for s in [95, 70, 69.9, 60, 49, 0]:
    print(f"{s:>5} -> {classify(s)}")
