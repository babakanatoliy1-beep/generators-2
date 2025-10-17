def main():
    # Зчитуємо розміри матриці
    n, m = map(int, input().split())
    
    # Зчитуємо матрицю
    A = [list(map(int, input().split())) for _ in range(n)]
    
    # Зчитуємо координати блоку
    L1, R1, L2, R2 = map(int, input().split())
    
    # Виводимо потрібний блок
    for i in range(L1 - 1, R1):
        print(*A[i][L2 - 1:R2])

main()
