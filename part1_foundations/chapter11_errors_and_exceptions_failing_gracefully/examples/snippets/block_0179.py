raise InvalidAgeError("...") from None      # suppress the chained cause
raise RuntimeError("wrapping") from err     # keep the cause visible
