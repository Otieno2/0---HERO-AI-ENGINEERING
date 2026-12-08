def to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

def to_kelvin_from_fahrenheit(fahrenheit):
    return (fahrenheit - 32) * 5 / 9 + 273.15

def to_kelvin(celsius):
    return to_kelvin_from_fahrenheit(to_fahrenheit(celsius))

print(to_fahrenheit(25))      # 77.0
print(to_kelvin(25))          # 298.15
