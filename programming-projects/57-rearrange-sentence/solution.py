def rearrange_sentence(sentence: str) -> str:
    """
    Rearrange words in `sentence` by the embedded 1-based position digit
    each word contains.

    Each word carries exactly one digit (1-9) that marks its target index
    in the output sentence.  We extract the digit as the sort key, strip
    it from the word, then rejoin in sorted order.
    """
    placed = []
    for word in sentence.split():
        # The digit in each word is unique (1-9) and indicates its
        # 1-based position in the rearranged sentence.
        position = next(int(char) for char in word if char.isdigit())
        # Remove all digits; letters and other characters are kept intact.
        clean = ''.join(char for char in word if not char.isdigit())
        placed.append((position, clean))
    # Sort by position (ascending) and extract the clean word strings.
    return ' '.join(word for _, word in sorted(placed))
