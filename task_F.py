def max_tax_firm(incomes, taxes):
    """
    Функція обчислює номер фірми, яка сплачує найбільший податок.
    incomes — список доходів фірм
    taxes — список податкових ставок (%)
    """
    # Створюємо список фактичних податків для кожної фірми
    actual_taxes = [incomes[i] * taxes[i] / 100 for i in range(len(incomes))]

    # Знаходимо максимальний податок
    max_tax = max(actual_taxes)

    # Знаходимо перший індекс фірми, у якої податок дорівнює максимальному
    firm_index = actual_taxes.index(max_tax)

    # Повертаємо номер фірми (нумерація з 1)
    return firm_index + 1


# --- Основна частина програми ---
N = int(input())                      # Кількість фірм
incomes = list(map(int, input().split()))  # Доходи фірм
taxes = list(map(int, input().split()))    # Податки у відсотках

# Викликаємо функцію
result = max_tax_firm(incomes, taxes)

# Виводимо номер фірми
print(result)
