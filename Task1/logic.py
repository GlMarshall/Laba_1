import math

def calculate_z1(a):
    if a < 0:
        raise ValueError("The number under the root cannot be negative (a < 0).")

    a_4root = a ** 0.25

    root1 = a + 4 * a_4root + 4
    root2 = a - 4 * a_4root + 4

    if root1 < 0 or root2 < 0:
        raise ValueError("Negative expression under the square root in Z1.")

    denominator = 4 * a_4root
    if denominator == 0:
        raise ValueError("Division by zero in Z1 (a = 0).")

    z1 = (math.sqrt(root1) - math.sqrt(root2)) / denominator
    return z1

def calculate_z2(a):

    if a < 0:
        raise ValueError("The number under the root cannot be negative (a < 0).")

    a_4root = a ** 0.25

    denominator1 = a_4root - 2
    denominator2 = a_4root + 2

    if denominator1 == 0 or denominator2 == 0:
        raise ValueError("Division by zero in Z2 (a = 16).")

    z2 = (math.sqrt(a) - 4) / (denominator1 * denominator2)
    return z2