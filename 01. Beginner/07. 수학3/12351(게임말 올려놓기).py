# 링크 : https://jungol.co.kr/problem/12351
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
M:int = int(input().rstrip())

print(2 * (N - 1) * (M - 1))