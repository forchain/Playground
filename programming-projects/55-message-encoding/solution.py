def encode_message(message: str) -> str:
    # Reject inputs that are not exactly 9 lowercase alphabetic characters.
    if len(message) != 9 or not message.isalpha() or not message.islower():
        return 'invalid'

    # part_1 with step-3 numeric substitution on positions 0 and 2.
    # 'm' -> ord('m')-96 = 13, 'i' -> ord('i')-96 = 9.
    first = f'{ord(message[0])-96}{message[1]}{ord(message[2])-96}'

    # part_2: positions 3-5 reversed (step 4).
    second = message[3:6][::-1]

    # part_3: each character in positions 6-8 replaced by its alphabetical
    # successor with wraparound (z -> a).  ord('a') == 97, so the formula
    # maps 'a'..'z' to 'b'..'a' via modular arithmetic on a 0-based index.
    third = ''.join(chr((ord(char) - 97 + 1) % 26 + 97) for char in message[6:])

    # step_6: reorder as part_3 + part_1 + part_2
    return third + first + second
