# функція для вибору перших і останніх стовпчиків
def get_columns(a, k):
    n = len(a)     # кількість рядків
    m = len(a[0])  # кількість стовпців
    res = []       # список для результату

    # додаємо останні k стовпців
    for i in range(n):  # проходимо по кожному рядку
        row = []        # тимчасовий рядок
        for j in range(m - k, m):  # беремо останні k стовпців
            row.append(a[i][j])
        res.append(row)

    # додаємо перші k стовпців
    for i in range(n):
        row = []
        for j in range(k):  # беремо перші k стовпців
            row.append(a[i][j])
        res.append(row)

    return res  # повертаємо нову таблицю


def main():
    # зчитуємо розміри матриці
    n, m = map(int, input().split())

    # зчитуємо матрицю
    a = []
    for i in range(n):
        row = list(map(int, input().split()))
        a.append(row)

    # зчитуємо k
    k = int(input())

    # викликаємо функцію
    result = get_columns(a, k)

    # виводимо результат
    for row in result:
        print(*row)


# запуск програми
main()
