from math import isqrt

def solution(a, b, c):
    # A quadratic equation requires a non-zero leading coefficient;
    # otherwise it degenerates to a linear equation.
    if a == 0:
        raise ValueError("a 必须非零，方程才是二次方程")

    # Compute the discriminant D = b^2 - 4ac. The sign of D tells us
    # whether the roots are real (D >= 0) or complex; the problem
    # guarantees that the roots are integers, so D must be a perfect
    # square when the roots exist.
    discriminant = b * b - 4 * a * c

    # Take the exact integer square root and verify that D is a
    # perfect square. Using isqrt avoids floating-point rounding
    # errors that could corrupt large integer inputs.
    root = isqrt(discriminant)
    if root * root != discriminant:
        raise ValueError("题目保证根为整数")

    # The two numerators correspond to the two signs in the quadratic
    # formula: (-b + sqrt(D)) and (-b - sqrt(D)).
    first_num, second_num = -b + root, -b - root

    # Both numerators share the same denominator 2a.
    denominator = 2 * a

    # The problem promises integer roots, so each numerator must be
    # evenly divisible by the denominator; guard against violations.
    if first_num % denominator or second_num % denominator:
        raise ValueError("题目保证根为整数")

    # Integer division produces the exact roots; format them as a
    # space-separated string matching the required output shape.
    return f"{first_num // denominator} {second_num // denominator}"
