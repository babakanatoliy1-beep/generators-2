def get_submatrix(matrix, rows, cols):
    """
    Функція повертає нову матрицю, яка містить лише
    елементи з вказаних рядків і стовпчиків.
    """
    result = []  # створюємо порожній список для результату

    # проходимо по кожному номеру рядка зі списку rows
    for r in rows:
        new_row = []  # створюємо порожній рядок для нового результату

        # проходимо по кожному номеру стовпчика зі списку cols
        for c in cols:
            # додаємо елемент із вихідної матриці
            # віднімаємо 1, бо у Python нумерація починається з нуля
            new_row.append(matrix[r - 1][c - 1])

        # додаємо сформований рядок у нову матрицю
        result.append(new_row)

    return result  # повертаємо готову нову матрицю


# --- Основна частина програми ---

# Зчитуємо розміри матриці
n, m = map(int, input().split())

# Зчитуємо саму матрицю (n рядків по m чисел)
matrix = []
for _ in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

# Зчитуємо кількість потрібних рядків
k1 = int(input())
rows = list(map(int, input().split()))

# Зчитуємо кількість потрібних стовпчиків
k2 = int(input())
cols = list(map(int, input().split()))

# Викликаємо функцію, щоб отримати потрібну підматрицю
submatrix = get_submatrix(matrix, rows, cols)

# Виводимо результат — нову матрицю
for row in submatrix:
    print(*row)
