def process_array(a, operations):
    """
    Функція виконує задані операції з масивом a.
    Можливі операції:
    1 i      — видалити елемент за індексом i
    2 i x    — вставити елемент x на позицію i
    3 r      — зсунути масив вліво на r позицій
    4 r      — зсунути масив вправо на r позицій
    """

    for op in operations:
        if op[0] == 1:
            # 1 i — видалення елемента з індексом i
            i = op[1] - 1
            del a[i]

        elif op[0] == 2:
            # 2 i x — вставлення елемента x у позицію i
            i, x = op[1] - 1, op[2]
            a.insert(i, x)

        elif op[0] == 3:
            # 3 r — зсув вліво на r позицій
            r = op[1] % len(a)  # на випадок, якщо r > довжини масиву
            a = a[r:] + a[:r]

        elif op[0] == 4:
            # 4 r — зсув вправо на r позицій
            r = op[1] % len(a)
            a = a[-r:] + a[:-r]

    return a


# --- Основна частина програми ---
n = int(input())                       # кількість елементів
a = list(map(int, input().split()))    # сам масив
k = int(input())                       # кількість операцій

operations = [list(map(int, input().split())) for _ in range(k)]

result = process_array(a, operations)

print(*result)
