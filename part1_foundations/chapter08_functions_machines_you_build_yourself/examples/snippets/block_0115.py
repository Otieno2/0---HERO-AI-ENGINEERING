def band(score, pass_mark=50):
    if score >= pass_mark:
        return "pass"
    return "fail"

print(band(72))            # pass
print(band(45))            # fail
print(band(45, pass_mark=40))   # pass
