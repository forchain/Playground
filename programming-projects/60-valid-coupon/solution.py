def validate_coupon(code: str) -> str:
    # Length gate: most invalid inputs are eliminated here.
    valid = 10 <= len(code) <= 12
    # First 3 chars must be distinct uppercase letters.
    valid = valid and code[:3].isalpha() and code[:3].isupper() and len(set(code[:3])) == 3
    # Characters 4-7: 4-digit year between 1900 and 2019 inclusive.
    valid = valid and code[3:7].isdigit() and 1900 <= int(code[3:7]) <= 2019
    # Last character must be a single uppercase letter.
    valid = valid and code[-1].isalpha() and code[-1].isupper()
    # Characters 8 to second-last: discount amount from the known set.
    valid = valid and code[7:-1] in {'10', '20', '50', '100', '200', '500', '1000'}
    return code[0] if valid else code[-1]
