# 링크 : https://jungol.co.kr/problem/2077
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
switches:list = [0] + list(map(int, input().split()))
M:int = int(input().rstrip())

for _ in range(M):
    gender, number = map(int, input().split())

    if gender == 1:
        for i in range(number, N + 1, number):
            switches[i] ^= 1
    else:
        switches[number] ^= 1
        left = number - 1
        right = number + 1

        while left >= 1 and right <= N and switches[left] == switches[right]:
            switches[left] ^= 1
            switches[right] ^= 1
            left -= 1
            right += 1

for i in range(1, N + 1, 20):
    print(*switches[i:i + 20])