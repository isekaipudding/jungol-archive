# 링크 : https://jungol.co.kr/problem/5722
import sys

read = sys.stdin.buffer.read

tokens:list = read().split()
data = iter(tokens)

N:int = int(next(data))
M:int = int(next(data))

result:int = int(next(data)) % M

for op, num_token in zip(data, data):
    number:int = int(num_token)

    if op == b"+":
        result = (result + number) % M
    elif op == b"-":
        result = (result - number) % M
    elif op == b"x":
        result = (result * number) % M

print(result)