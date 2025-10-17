# Функція для читання матриці і виводу потрібних рядків
def main():
    # Зчитуємо розміри матриці
    n, m = map(int, input().split())
    
    # Зчитуємо матрицю
    A = [list(map(int, input().split())) for _ in range(n)]
    
    # Зчитуємо число k
    k = int(input())
    
    # Виводимо останні k рядків
    for row in A[-k:]:
        print(*row)
    
    # Виводимо перші k рядків
    for row in A[:k]:
        print(*row)

# Виклик функції
main()
