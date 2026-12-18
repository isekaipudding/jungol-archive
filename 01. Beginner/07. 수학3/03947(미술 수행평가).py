# 링크 : https://jungol.co.kr/problem/3947
import sys

input = sys.stdin.readline

a, b = map(int, input().split())
c, d = map(int, input().split())

L:list = [(a, b), (c, d)]

L.sort(key=lambda x: x[0])

a, b, c, d = L[0][0], L[0][1], L[1][0], L[1][1]

if b <= c:
    print((b - a) + (d - c))
else:
    result = d - a
    if a > c:
       result += a - c
    if b > d:
        result += b - d
    print(result)