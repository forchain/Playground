def solution(n):
    # abs removes the sign so that negative numbers are handled correctly;
    # e.g. -2059 becomes 2059.
    # str() expands the integer into individual decimal digit characters,
    # making each place accessible as a separate token.
    # int(ch) for ch in ... converts each character back to its numeric value,
    # and sum() aggregates them into the final digit sum.
    return sum(int(ch) for ch in str(abs(n)))
