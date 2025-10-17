def get_columns(matrix, cols):
    """
    Функція повертає нову матрицю, що містить лише вибрані стовпчики.
    Використовує генератори списків.
    """
    # Для кожного рядка беремо лише ті елементи, що мають індекси зі списку cols
    return [[row[c - 1] for c in cols] for row in matrix]


# --- Основна частина програми ---

# Зчитуємо розміри матриці
n, m = map(int, input().split())

# Зчитуємо матрицю з генератором списків
matrix = [list(map(int, input().split())) for _ in range(n)]

# Зчитуємо кількість потрібних стовпчиків
k = int(input())
cols = list(map(int, input().split()))

# Отримуємо підматрицю за допомогою функції
new_matrix = get_columns(matrix, cols)

# Виводимо результат
for row in new_matrix:
    print(*row)
