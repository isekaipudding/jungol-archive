# 링크 : https://jungol.co.kr/problem/6073
import sys

input = sys.stdin.readline

while True:
    C, W, L, P = map(int, input().split())
    
    if C == 0 and W == 0 and L == 0 and P == 0:
        break
    
    print(pow(C, W * L * P))