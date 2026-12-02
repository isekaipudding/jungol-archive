# 링크 : https://jungol.co.kr/problem/10068
import sys
import math

input = sys.stdin.readline

# floor((1 + sqrt(5)) * n / 2)의 오차 없는 정수 계산
def floor_phi(n:int) -> int:
    return (n + math.isqrt(5 * n * n)) >> 1

# S(n) = sum_{k=1..n} floor(phi * k) 를 베티 정리 점화식으로 O(log n) 계산
def sum_floor_phi(n:int) -> int:
    total:int = 0
    sign:int = 1
    while n > 0:
        N:int = floor_phi(n)
        m:int = N - n
        total += sign * ((N * (N + 1) - m * (m + 1)) >> 1)
        sign = -sign
        n = m
    return total

# 1 <= A <= X, 1 <= B <= Y 중 A > phi * B 를 만족하는 쌍의 개수
def count_prefix(X:int, Y:int) -> int:
    if X <= 0 or Y <= 0:
        return 0
    limit_b:int = floor_phi(X) - X
    m:int = Y if Y < limit_b else limit_b
    if m <= 0:
        return 0
    return m * X - sum_floor_phi(m)

# A1 <= A <= A2, B1 <= B <= B2 중 A > phi * B 를 만족하는 쌍의 개수
def count_rect(A1:int, A2:int, B1:int, B2:int) -> int:
    return (
        count_prefix(A2, B2)
        - count_prefix(A1 - 1, B2)
        - count_prefix(A2, B1 - 1)
        + count_prefix(A1 - 1, B1 - 1)
    )

T:int = int(input().rstrip())

for number in range(1, T + 1, 1):
    A1, A2, B1, B2 = map(int, input().split())
    result:int = count_rect(A1, A2, B1, B2) + count_rect(B1, B2, A1, A2)
    print(f"Case #{number}: {result}")