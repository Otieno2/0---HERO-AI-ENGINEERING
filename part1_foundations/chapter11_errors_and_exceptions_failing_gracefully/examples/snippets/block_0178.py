class InvalidAgeError(ValueError):
    """Raised when an age is outside the accepted range."""


def set_age(age):
    if not isinstance(age, int):
        raise TypeError("age must be an int")
    if age < 0 or age > 120:
        raise InvalidAgeError(f"age out of range: {age}")
    return age

try:
    set_age(200)
except InvalidAgeError as err:
    print(err)          # age out of range: 200
