# 링크 : https://jungol.co.kr/problem/9992
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
L:list = [
    tuple(map(int, input().split()))
    for _ in range(N)
]

L.sort(
    key=lambda x:
        (x[0], -x[1], x[2], -x[3], x[4])
)

for n in L:
    print(*n)