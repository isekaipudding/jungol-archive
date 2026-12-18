# 링크 : https://jungol.co.kr/problem/12240
import sys

input = sys.stdin.readline

def dfs(start:int, end:int) -> int:
    visited:list = [False] * (N + 1)
    stack:list = [(start, 0)]
    visited[start] = True

    while stack:
        node, distance = stack.pop()

        if node == end:
            return distance

        for next_node, weight in graph[node]:
            if not visited[next_node]:
                visited[next_node] = True
                stack.append((next_node, distance + weight))

    return -1

N, M = map(int, input().split())
S, E = map(int, input().split())

graph:list[list[tuple[int, int]]] = [[] for _ in range(N + 1)]

for _ in range(M):
    A, B, T = map(int, input().split())
    graph[A].append((B, T))
    graph[B].append((A, T))

print(dfs(S, E))