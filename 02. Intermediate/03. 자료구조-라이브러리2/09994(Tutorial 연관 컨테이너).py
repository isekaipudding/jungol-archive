# 링크 : https://jungol.co.kr/problem/9994
import sys

input = sys.stdin.readline

Q:int = int(input().rstrip())

keys:set = set()
D:dict = dict()

for _ in range(Q):
    query:list = list(map(str, input().split()))
    
    cmd = query[0]
    
    if cmd == "f":
        x = int(query[1])
        if x in keys:
            print(f"YES {D[x]}")
        else:
            print("NO")
    if cmd == "a":
        x = int(query[1])
        if x not in keys:
            D[x] = 1
            keys.add(x)
        else:
            D[x] += 1
    if cmd == "c":
        print(len(keys))