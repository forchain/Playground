def solution(text):
    # Use a list as a buffer: repeated string concatenation is O(n^2)
    # in CPython for large inputs, while list append is amortized O(1)
    # and "".join(...) builds the final string in linear time.
    result = []

    # Scan the input once, left to right, preserving the original order
    # of every character that is not an ordinary space.
    for character in text:
        if character != " ":
            # Keep non-space characters exactly as they appear.
            result.append(character)

    # Collapse the collected characters into the output string.
    return "".join(result)
