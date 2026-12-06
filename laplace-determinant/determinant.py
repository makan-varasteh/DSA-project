def get_minor(matrix: list[list[float]], row: int, col: int) -> list[list[float]]:
    return [
        [matrix[i][j] for j in range(len(matrix)) if j != col]
        for i in range(len(matrix))
        if i != row
    ]


def determinant_laplace(matrix: list[list[float]]) -> float:
    n = len(matrix)
    if n == 0 :
        raise ValueError("ماتریس باید مربعی و غیرخالی باشد.")

    if n == 1:
        return matrix[0][0]
    if n == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

    det = 0
    for col in range(n):
        if matrix[0][col] == 0:
            continue
        sign = -1 if col % 2 else 1
        minor = get_minor(matrix, 0, col)
        det += sign * matrix[0][col] * determinant_laplace(minor)

    return det


def read_matrix_from_input() -> list[list[float]]:
    n = int(input('ابعاد ماتریس: '))
    print('آرایه های هر سطر رو دونه دونه وارد کنید اعداد با فاصله باشند')
    matrix = []
    for i in range(n):
        row = list(map(float, input().split()))
        if len(row) != n:
            raise ValueError('درست وارد کنید')
        matrix.append(row)
    return matrix


if __name__ == "__main__":

    user_matrix = read_matrix_from_input()
    result = determinant_laplace(user_matrix)
    print(f"دترمینان ماتریس: {result}")
