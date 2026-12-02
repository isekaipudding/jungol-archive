# 링크 : https://jungol.co.kr/problem/6289
import sys
from itertools import islice

read = sys.stdin.buffer.read

token_iter = map(int, read().split())
N:int = next(token_iter)
M:int = next(token_iter)

# 리프의 좌우 순서를 유지하기 위해 2의 거듭제곱 크기(size)로 패딩
size:int = 1 << (N - 1).bit_length()
tree:list = [0] * (2 * size)

# 1. 리프 [size, size + N)에 각 박스의 초기 한계 적재량 입력
tree[size : size + N] = islice(token_iter, N)

# 2. 바텀-업 최댓값 트리 빌드
for i in range(size - 1, 0, -1):
    left_value:int = tree[i << 1]
    right_value:int = tree[i << 1 | 1]
    tree[i] = left_value if left_value > right_value else right_value

# 3. 물건별 트리 위 이진 탐색(하강) + 점 갱신(상승)
result:list = ["0"] * M
for i, weight in enumerate(islice(token_iter, M)):
    # 전체 최댓값이 물건 무게보다 작으면 어떤 박스에도 적재 불가
    if tree[1] < weight:
        continue

    # 루트(1)에서 시작해 왼쪽 자식이 weight 이상이면 왼쪽, 아니면 오른쪽으로 하강
    index:int = 1
    while index < size:
        index <<= 1
        if tree[index] < weight:
            index |= 1

    # 1-based 박스 번호 기록
    result[i] = str(index - size + 1)

    # 선택된 박스의 남은 적재량 차감 후 부모 방향으로 최댓값 갱신
    tree[index] -= weight
    index >>= 1
    while index:
        left_value = tree[index << 1]
        right_value = tree[index << 1 | 1]
        new_max:int = left_value if left_value > right_value else right_value
        if tree[index] == new_max:
            break  # 조상 최댓값이 변하지 않으면 조기 종료
        tree[index] = new_max
        index >>= 1

print(*result)