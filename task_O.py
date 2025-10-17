# Функція для повороту матриці на 270 градусів
def rotate_270(matrix):
    # Транспонуємо матрицю (рядки стають стовпцями)
    transposed = list(zip(*matrix))
    # Перевертаємо порядок рядків — це дає ефект повороту на 270°
    rotated = transposed[::-1]
    # Перетворюємо кортежі в списки
    return [list(row) for row in rotated]

# Зчитуємо розміри матриці
n, m = map(int, input().split())

# Зчитуємо саму матрицю
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

# Повертаємо матрицю на 270 градусів
result = rotate_270(matrix)

# Виводимо результат
for row in result:
    print(*row)
