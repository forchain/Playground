def expensive_words(sentence: str) -> int:
    total = 0
    for token in sentence.split():
        # Keep only alphabetic characters; punctuation and other symbols
        # are excluded from both value calculation and uppercase checking.
        letters = [char for char in token if char.isalpha()]

        # Map each letter to its position in the alphabet.
        # ord('a') = 97, so ord(char.lower()) - ord('a') gives 0-25,
        # and +1 shifts the range to 1-26 (a=1, b=2, ..., z=26).
        # Lowercasing first makes the mapping case-insensitive.
        value = sum(ord(char.lower()) - ord('a') + 1 for char in letters)

        # Only double the value when every letter is uppercase.
        # If the word contains no alphabetic letters, the condition is
        # skipped to avoid a false-positive all-uppercase result.
        if letters and all(char.isupper() for char in letters):
            value *= 2
        total += value
    return total
