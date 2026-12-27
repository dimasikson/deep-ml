def dot_product(x: list[int|float], y: list[int|float]) -> int|float:
    return sum(i * j for i, j in zip(x, y))


def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    if len({len(r) for r in a}) > 1: return -1
    if len(a[0]) != len(b): return -1
    return [dot_product(row, b) for row in a]
