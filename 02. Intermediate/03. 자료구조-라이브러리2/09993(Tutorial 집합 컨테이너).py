# 링크 : https://jungol.co.kr/problem/9993
import sys

input = sys.stdin.readline

Q:int = int(input().rstrip())
S:set = set()

for _ in range(Q):
    query:list = list(map(str, input().split()))
    cmd, number = query[0], int(query[1])
    
    if cmd == "i":
        S.add(number)
    if cmd == "r":
        S.discard(number)

print(*sorted(list(S)))