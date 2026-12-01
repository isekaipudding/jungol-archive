# 링크 : https://jungol.co.kr/problem/1844
import sys
from itertools import islice

# 입력이 엄청 많아서 read로 대체합니다.
read = sys.stdin.buffer.read

token_iter = map(int, sys.stdin.buffer.read().split())
N:int = next(token_iter)
M:int = next(token_iter)

# 0-based로 통일: line[position] = 학생 번호(0 ~ N-1)
line:list = [s - 1 for s in islice(token_iter, N)]

# 크기 2 * N 바텀-업 세그먼트 트리 (인덱스 = 학생 번호, 값 = 현재 위치)
segment_min:list = [0] * (2 * N)
segment_max:list = [0] * (2 * N)

for position, student in enumerate(line):
    index:int = N + student
    segment_min[index] = position
    segment_max[index] = position

for i in range(N - 1, 0, -1):
    left_child:int = i << 1
    right_child:int = left_child | 1

    a:int = segment_min[left_child]
    b:int = segment_min[right_child]
    segment_min[i] = a if a < b else b

    a = segment_max[left_child]
    b = segment_max[right_child]
    segment_max[i] = a if a > b else b

def update(student:int, new_position:int) -> None:
    p:int = N + student
    segment_min[p] = new_position
    segment_max[p] = new_position
    p >>= 1
    while p:
        left_child:int = p << 1
        right_child:int = left_child | 1

        a:int = segment_min[left_child]
        b:int = segment_min[right_child]
        segment_min[p] = a if a < b else b

        a = segment_max[left_child]
        b = segment_max[right_child]
        segment_max[p] = a if a > b else b

        p >>= 1

def query(left:int, right:int) -> int:
    # 0-based 반열린 구간 [left, right)의 (최대 위치 - 최소 위치) 반환
    left += N
    right += N
    mn:int = N
    mx:int = -1

    while left < right:
        if left & 1:
            v:int = segment_min[left]
            if v < mn:
                mn = v
            v = segment_max[left]
            if v > mx:
                mx = v
            left += 1
        if right & 1:
            right -= 1
            v = segment_min[right]
            if v < mn:
                mn = v
            v = segment_max[right]
            if v > mx:
                mx = v
        left >>= 1
        right >>= 1

    return mx - mn

# 좀 더 편안하게 값을 입력 받기 위해 __next__로 next()를 대체합니다.
next_int = token_iter.__next__
for _ in range(M):
    cmd:int = next_int()
    x:int = next_int()
    y:int = next_int()

    if cmd == 1:
        # 위치 X, Y(1-based -> 0-based)에 있는 두 학생을 스왑
        px:int = x - 1
        py:int = y - 1
        u:int = line[px]
        v:int = line[py]
        line[px] = v
        line[py] = u
        update(u, py)
        update(v, px)
    else:
        # 학생 번호 [x, y]
        if query(x - 1, y) == y - x:
            print("YES")
        else:
            print("NO")