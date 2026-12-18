# 링크 : https://jungol.co.kr/problem/1039
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())

result:int = (N + 1) * (N + 2) // 2
print(result)