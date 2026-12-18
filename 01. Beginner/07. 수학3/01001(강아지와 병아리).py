# 링크 : https://jungol.co.kr/problem/1001
import sys

input = sys.stdin.readline

while True:
    a, b = map(int, input().split())
    
    # 탈출 조건
    if a == 0 and b == 0:
        break
    
    # 입력 범위 초과
    if not (0 <= a <= 1000) or not (0 <= b <= 4000):
        print("INPUT ERROR!")
        continue
    
    # 불가능한 경우 1
    if b - 2 * a < 0 or (b - 2 * a) % 2:
        print(0)
        continue
    
    # 불가능한 경우 2
    if 4 * a - b < 0 or (4 * a - b) % 2:
        print(0)
        continue
    
    x, y = (b - 2 * a) // 2, (4 * a - b) // 2
    print(x, y)