def expanded_form(number: int) -> str:
    # Convert to string so we can inspect each digit in its original
    # positional order without losing leading-zero information.
    digits = str(number)

    # Build each term: non-zero digit followed by enough '0's to
    # represent its place value in the decimal system.
    # e.g. for "35" at index 0 the digit '3' needs 1 trailing zero
    # because it occupies the 10^1 place.
    #
    # Why this formula is correct: the number of zeros appended equals
    # the exponent of 10 for that position, which is
    # (total_digits - 1 - index). Skipping zero digits is safe because
    # "0" * k contributes only zeros to the sum, which is neutral.
    terms = [digit + '0' * (len(digits) - index - 1)
             for index, digit in enumerate(digits) if digit != '0']

    # Reconstruct the expanded form with " + " between non-zero terms.
    # Edge case: if the input was 0, digits == "0" and terms is empty;
    # in that case the expanded form is simply "0".
    return ' + '.join(terms) if terms else '0'
