from itertools import product


def alternating(height, first, second):
    return first ** ((height + 1) // 2) * second ** (height // 2)


def formula(height, width):
    def components(size):
        return (
            2**size + alternating(size, 1, 3) + alternating(size, 3, 1),
            alternating(size, 1, 2) + alternating(size, 2, 1),
        )

    height_u, height_v = components(height)
    width_u, width_v = components(width)
    return 2 * (height_u + width_u - 10 + (height_v - 4) * (width_v - 4))


def successor_rows(row, maximum):
    alphabet = range(maximum + 1)
    stress = 2 * maximum - 2

    def extend(prefix):
        index = len(prefix) - 1
        if index == len(row) - 1:
            yield prefix
            return
        zero_difference = prefix[-1] + row[index + 1] - row[index]
        for candidate in (zero_difference - stress, zero_difference + stress):
            if candidate in alphabet:
                yield from extend(prefix + (candidate,))

    for first in alphabet:
        yield from extend((first,))


def literal_counts(maximum, width):
    rows = list(product(range(maximum + 1), repeat=width))
    transitions = [(row, next_row) for row in rows for next_row in successor_rows(row, maximum)]
    weights = dict.fromkeys(rows, 1)
    for height in range(2, 11):
        updated = dict.fromkeys(rows, 0)
        for row, next_row in transitions:
            updated[next_row] += weights[row]
        weights = updated
        yield height, sum(weights.values())


def determinant(matrix):
    order = len(matrix)
    denominator = 1
    sign = 1
    for index in range(order - 1):
        pivot_row = next((row for row in range(index, order) if matrix[row][index]), None)
        if pivot_row is None:
            return 0
        if pivot_row != index:
            matrix[index], matrix[pivot_row] = matrix[pivot_row], matrix[index]
            sign = -sign
        pivot = matrix[index][index]
        for row in range(index + 1, order):
            for col in range(index + 1, order):
                value = pivot * matrix[row][col] - matrix[row][index] * matrix[index][col]
                matrix[row][col], remainder = divmod(value, denominator)
                if remainder:
                    raise ArithmeticError('Nonintegral fraction-free elimination step')
            matrix[row][index] = 0
        denominator = pivot
    return sign * matrix[-1][-1]


def multiply(left, right):
    product_coefficients = [0] * (len(left) + len(right) - 1)
    for left_index, left_coefficient in enumerate(left):
        for right_index, right_coefficient in enumerate(right):
            product_coefficients[left_index + right_index] += left_coefficient * right_coefficient
    return product_coefficients


def check_slices():
    cubic_denominator = multiply([1, -2], [1, 0, -3])
    sextic_denominator = multiply(cubic_denominator, multiply([1, -1], [1, 0, -2]))
    for width in range(2, 13):
        values = [formula(height, width) for height in range(2, 42)]
        denominator = cubic_denominator if width == 2 else sextic_denominator
        order = len(denominator) - 1
        if any(multiply([0] + values, denominator)[order + 1:41]):
            raise ValueError(f'Slice recurrence fails at width {width}')
        if not determinant([[values[row + col] for col in range(order)] for row in range(order)]):
            raise ValueError(f'Singular slice Hankel matrix at width {width}')
    for width, denominator, numerator in [
        (2, cubic_denominator, [0, 20, 0, -72]),
        (3, sextic_denominator, [0, 40, -52, -220, 272, 288, -336]),
    ]:
        coefficients = [0] + [formula(height, width) for height in range(2, 42)]
        if multiply(coefficients, denominator)[:41] != numerator + [0] * (41 - len(numerator)):
            raise ValueError(f'Generating function fails at width {width}')
    print('The width-two and width-three generating functions agree through degree 40.')
    print('Slice recurrences agree through height 41 for widths 2 through 12; '
          'their first Hankel matrices of orders three and six are nonsingular, respectively.')


def main():
    count = 0
    for maximum in range(3, 9):
        for width in range(2, 5):
            for height, actual in literal_counts(maximum, width):
                expected = formula(height, width)
                if actual != expected:
                    raise ValueError((maximum, height, width, actual, expected))
                count += 1
    print(f'Literal block counts agree with Theorem 1 on {count} rectangles: '
          '3 <= M <= 8, 2 <= h <= 10, 2 <= w <= 4.')

    values = [formula(size, size) for size in range(2, 41)]
    signed_coefficients = (-24, 24, 26, -26, -9, 9, 1)
    for index in range(len(values) - 7):
        if values[index + 7] != sum(weight * values[index + lag]
                                    for lag, weight in enumerate(signed_coefficients)):
            raise ValueError(f'Diagonal identity fails at base index {index + 1}')
    print('Seven-lag identity agrees with the formula at base indices 1 through 32.')
    witness = determinant([[values[row + col] for col in range(7)] for row in range(7)])
    if witness == 0:
        raise ValueError('Singular seven-by-seven diagonal Hankel matrix')
    print(f'Determinant of (a(i+j+1)) for 0 <= i,j <= 6: {witness}.')
    check_slices()


if __name__ == '__main__':
    main()
