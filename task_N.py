# Функція для транспонування матриці
def transpose_matrix(matrix):
    # Використовуємо функцію zip для "перевернення" рядків у стовпці
    transposed = list(zip(*matrix))
    # Повертаємо список списків (а не кортежів)
    return [list(row) for row in transposed]

# Зчитуємо кількість рядків (n) і стовпців (m)
n, m = map(int, input().split())

# Зчитуємо саму матрицю
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

# Викликаємо функцію транспонування
result = transpose_matrix(matrix)

# Виводимо результат построчно
for row in result:
    print(*row)
