import time
import random

# ==============================================================================
# 1. АЛГОРИТМИ СОРТУВАННЯ
# ==============================================================================
def bubble_sort(arr):
    a = arr.copy()
    n = len(a)
    ops = 0
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            ops += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                ops += 3
                swapped = True
        if not swapped:
            break
    return a, ops

def selection_sort(arr):
    a = arr.copy()
    n = len(a)
    ops = 0
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            ops += 1
            if a[j] < a[min_idx]:
                min_idx = j
        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
            ops += 3
    return a, ops

def insertion_sort(arr):
    a = arr.copy()
    n = len(a)
    ops = 0
    for i in range(1, n):
        key = a[i]
        ops += 1
        j = i - 1
        while j >= 0:
            ops += 1
            if a[j] > key:
                a[j + 1] = a[j]
                ops += 1
                j -= 1
            else:
                break
        a[j + 1] = key
        ops += 1
    return a, ops

def shell_sort(arr):
    a = arr.copy()
    n = len(a)
    ops = 0
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = a[i]
            ops += 1
            j = i
            while j >= gap:
                ops += 1
                if a[j - gap] > temp:
                    a[j] = a[j - gap]
                    ops += 1
                    j -= gap
                else:
                    break
            a[j] = temp
            ops += 1
        gap //= 2
    return a, ops

def quick_sort(arr):
    a = arr.copy()
    ops = [0]

    def _qs(low, high):
        if low < high:
            p = _partition(low, high)
            _qs(low, p - 1)
            _qs(p + 1, high)

    def _partition(low, high):
        pivot = a[high]
        ops[0] += 1
        i = low - 1
        for j in range(low, high):
            ops[0] += 1
            if a[j] <= pivot:
                i += 1
                if i != j:
                    a[i], a[j] = a[j], a[i]
                    ops[0] += 3
        if i + 1 != high:
            a[i + 1], a[high] = a[high], a[i + 1]
            ops[0] += 3
        return i + 1

    _qs(0, len(a) - 1)
    return a, ops[0]

# ==============================================================================
# 2. ПОШУК МАКСИМУМУ (РЕЖИМ А: ДІЇ, РЕЖИМ B: ЧАС)
# ==============================================================================
def find_max_actions(arr):
    if not arr:
        return None, 0
    max_val = arr[0]
    ops = 1
    for i in range(1, len(arr)):
        ops += 1
        if arr[i] > max_val:
            max_val = arr[i]
            ops += 1
    return max_val, ops

def find_max_time_ms(arr):
    start = time.perf_counter()
    if not arr:
        return None, (time.perf_counter() - start) * 1000.0
    max_val = arr[0]
    for i in range(1, len(arr)):
        if arr[i] > max_val:
            max_val = arr[i]
    elapsed_ms = (time.perf_counter() - start) * 1000.0
    return max_val, elapsed_ms

# ==============================================================================
# 3. ЛІНІЙНИЙ ПОШУК, СУМУВАННЯ ТА МНОЖЕННЯ МАТРИЦЬ
# ==============================================================================
def linear_search(arr, target):
    ops = 0
    for idx, val in enumerate(arr):
        ops += 1
        if val == target:
            return idx, ops
    return -1, ops

def matrix_add(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    ops = 0
    for i in range(n):
        for j in range(n):
            C[i][j] = A[i][j] + B[i][j]
            ops += 2
    return C, ops

def matrix_mul(A, B):
    n = len(A)
    C = [[0] * n for _ in range(n)]
    ops = 0
    for i in range(n):
        for j in range(n):
            s = 0
            for k in range(n):
                s += A[i][k] * B[k][j]
                ops += 2
            C[i][j] = s
            ops += 1
    return C, ops

# ==============================================================================
# ДЕМОНСТРАЦІЯ ТА ВИВЕДЕННЯ РЕЗУЛЬТАТІВ ДЛЯ СКРІНШОТІВ
# ==============================================================================
if __name__ == "__main__":
    print("=== 1. ТЕСТУВАННЯ АЛГОРИТМІВ СОРТУВАННЯ ===")
    sample = [5, 1, 4, 2, 8]
    print("Вхідний масив:", sample)
    print("Bubble Sort:   ", bubble_sort(sample))
    print("Selection Sort:", selection_sort(sample))
    print("Insertion Sort:", insertion_sort(sample))
    print("Shell Sort:    ", shell_sort(sample))
    print("Quick Sort:    ", quick_sort(sample))

    print("\n=== 2. ПОШУК МАКСИМУМУ (РЕЖИМИ A ТА B) ===")
    for n in [10, 50, 100, 1000, 10000]:
        arr = [random.randint(1, 100000) for _ in range(n)]
        _, ops = find_max_actions(arr)
        _, t_ms = find_max_time_ms(arr)
        print(f"n = {n:<6} | К_операцій = {ops:<7} | Час = {t_ms:.6f} мс")

    print("\n=== 3. ЛІНІЙНИЙ ПОШУК (КРАЩИЙ / СЕРЕДНІЙ / ГІРШИЙ) ===")
    for n in [10, 50, 100, 1000]:
        arr = list(range(n))
        _, ops_best = linear_search(arr, arr[0])
        _, ops_avg = linear_search(arr, arr[n // 2])
        _, ops_worst = linear_search(arr, -1)
        print(f"n = {n:<5} | Кращий: {ops_best:<4} | Середній: {ops_avg:<5} | Гірший: {ops_worst}")

    print("\n=== 4. СУМУВАННЯ ТА МНОЖЕННЯ МАТРИЦЬ (2x2) ===")
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    C_add, ops_add = matrix_add(A, B)
    C_mul, ops_mul = matrix_mul(A, B)
    print(f"Сума матриць:    {C_add}, операцій = {ops_add}")
    print(f"Добуток матриць: {C_mul}, операцій = {ops_mul}")