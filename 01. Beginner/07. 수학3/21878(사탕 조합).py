# 링크 : https://jungol.co.kr/problem/21878
import sys

input = sys.stdin.readline

N, R = map(int, input().split())

fact:list = [0] * (N + 1)

# 초기식
fact[0] = 1

# 점화식
for i in range(1, N + 1, 1):
    fact[i] = i * fact[i - 1]

result:int = fact[N] // fact[R] // fact[N - R]

print(result)