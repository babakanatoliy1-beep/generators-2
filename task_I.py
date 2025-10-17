def func(n, m):
    # Зчитуємо саму матрицю
    A = [list(map(int, input().split())) for _ in range(n)]

    # Зчитуємо кількість рядків і їх індекси
    data = list(map(int, input().split()))
    k = data[0]
    rows = data[1:]

    # Виводимо потрібні рядки
    for r in rows:
        print(*A[r - 1])

# Зчитуємо розміри матриці
n, m = map(int, input().split())

func(n, m)
