# 링크 : https://jungol.co.kr/problem/26096
import sys
from collections import deque

input = sys.stdin.readline

def bfs(start:int, end:int) -> int:
    distance:list = [-1] * (N + 1)
    distance[start] = 0
    queue:deque[int] = deque([start])

    while queue:
        node:int = queue.popleft()

        for next_node in graph[node]:
            if distance[next_node] == -1:
                distance[next_node] = distance[node] + 1
                if next_node == end:
                    return distance[next_node]
                queue.append(next_node)

    return -1

N, M = map(int, input().split())
S, E = map(int, input().split())

graph:list[list[int]] = [[] for _ in range(N + 1)]

for _ in range(M):
    A, B = map(int, input().split())
    graph[A].append(B)
    graph[B].append(A)

print(bfs(S, E))