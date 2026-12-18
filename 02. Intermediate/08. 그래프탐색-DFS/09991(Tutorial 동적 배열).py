# 링크 : https://jungol.co.kr/problem/9991
import sys

input = sys.stdin.readline
write = sys.stdout.write

N, M = map(int, input().split())

graph:list = [[] for _ in range(N + 1)]

for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

for i in range(1, N + 1, 1):
    write(f"{len(graph[i])} ")
    print(*sorted(graph[i]))