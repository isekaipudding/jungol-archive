# 링크 : https://jungol.co.kr/problem/3519
import sys

input = sys.stdin.readline

def merge_sort(A:list, B:list, low:int, high:int) -> None:
    # 1. base condition
    if low >= high:
        return

    # 2. 분할(divide) 및 정복(conquer)
    mid:int = (low + high) // 2
    merge_sort(A, B, low, mid)
    merge_sort(A, B, mid + 1, high)

    # 3. 결합(merge)
    i:int = low
    j:int = mid + 1
    k:int = low

    while i <= mid and j <= high:
        if A[j] < A[i]:
            B[k] = A[j]
            j += 1
        else:
            B[k] = A[i]
            i += 1
        k += 1

    while i <= mid:
        B[k] = A[i]
        i += 1
        k += 1

    while j <= high:
        B[k] = A[j]
        j += 1
        k += 1

    # 4. 복사(copy)
    for i in range(low, high + 1):
        A[i] = B[i]

    # 출력
    print(*A)

N:int = int(input().rstrip())
A:list = list(map(int, input().split()))
B:list = [0] * N

merge_sort(A, B, 0, N - 1)