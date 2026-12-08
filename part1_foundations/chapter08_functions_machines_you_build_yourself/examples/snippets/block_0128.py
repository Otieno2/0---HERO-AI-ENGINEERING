def words(text):
    """Return the list of lowercase words in the text."""
    return text.lower().split()


def word_count(text):
    return len(words(text))


def longest_word(text):
    """Return the longest word, or '' for empty text."""
    found = words(text)
    if not found:
        return ""
    longest = found[0]
    for word in found:
        if len(word) > len(longest):
            longest = word
    return longest


def average_word_length(text):
    """Return mean word length rounded to 2 decimals, or 0.0 for empty text."""
    found = words(text)
    if not found:
        return 0.0
    total = 0
    for word in found:
        total = total + len(word)
    return round(total / len(found), 2)


def report(text):
    return (
        f"Words:      {word_count(text)}\n"
        f"Longest:    {longest_word(text)}\n"
        f"Avg length: {average_word_length(text)}"
    )


def main():
    text = "The curious engineer builds small tools every single day"
    print(report(text))

    assert word_count("") == 0
    assert word_count("one two three") == 3
    assert longest_word("") == ""
    assert longest_word("a bb ccc") == "ccc"
    assert average_word_length("") == 0.0
    assert average_word_length("aa bb") == 2.0
    print("all assertions passed")


if __name__ == "__main__":
    main()
