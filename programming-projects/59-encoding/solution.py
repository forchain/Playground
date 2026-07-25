def encode(message: str, key: int) -> str:
    # Convert the integer key into a string of its decimal digits.
    # Example: 1357 -> "1357"
    digits = str(key)

    # Collect individual sums; list append is O(1) amortized.
    sums = []

    for index, char in enumerate(message):
        # Map 'a'..'z' to 1..26 using ASCII offsets.
        # ord('a') == 97, so ord('a') - ord('a') + 1 == 1.
        letter_value = ord(char) - ord('a') + 1

        # Cycle through key digits: (index % len(digits)) wraps around
        # when the message is longer than the key.
        key_digit = int(digits[index % len(digits)])

        sums.append(str(letter_value + key_digit))

    # Join all partial sums with commas, no spaces.
    return ','.join(sums)
