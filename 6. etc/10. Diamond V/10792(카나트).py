# 링크 : https://jungol.co.kr/problem/10792
import sys

input = sys.stdin.readline

# 에디토리얼 : https://icpcarchive.github.io/ICPC-World-Finals/2015-ICPC-World-Finals/solutions/H.html

w, h, n = map(int, input().split())

# alpha = 1 - (h / w)^2 를 정수 차분으로 먼저 계산해 정밀도 손실 방지
alpha:float = ((w - h) * (w + h)) / (w * w)

# 1. 비율 r[i] = x[i] / x[i + 1] 전방향 계산 (r[0] = 0)
r:list = [0.0] * (n + 1)
for i in range(1, n + 1):
    r[i] = alpha / (2.0 - alpha * r[i - 1])

# 2. 최소 전체 굴착 비용
cost:float = (w + h) * ((w + h) - (w - h) * r[n]) * 0.25

# 3. x[n + 1] = w 에서 역방향 곱셈으로 각 샤프트 좌표 복원
x:list = [0.0] * (n + 2)
x[n + 1] = float(w)
for i in range(n, 0, -1):
    x[i] = x[i + 1] * r[i]

print(f"{cost:.9f}")

limit:int = n if n < 10 else 10
for i in range(1, limit + 1):
    print(f"{x[i]:.9f}")