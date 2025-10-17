def remove_elements(arr, indexes):
    """
    Функція видаляє елементи масиву arr,
    індекси яких задано у списку indexes.
    """
    # Генератор створює новий список без елементів із зазначених індексів
    return [x for i, x in enumerate(arr, start=1) if indexes.count(i) == 0]


# --- Основна частина програми ---
n = int(input())                     # кількість елементів у масиві
A = list(map(int, input().split()))  # сам масив
k = int(input())                     # кількість елементів для видалення
indexes = list(map(int, input().split()))  # індекси, які треба видалити

# Виклик функції
result = remove_elements(A, indexes)

# Виведення результату через пробіл
print(*result)
