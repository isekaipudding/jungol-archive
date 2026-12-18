# 링크 : https://jungol.co.kr/problem/2576
import sys

input = sys.stdin.readline

N:int = int(input().rstrip())
students:list = []

for _ in range(N):
    country, student_id, score = map(int, input().split())
    students.append((score, country, student_id))

students.sort(reverse=True)

country_count:dict = dict()
medal_count:int = 0

for score, country, student_id in students:
    if country_count.get(country, 0) < 2:
        print(country, student_id)
        country_count[country] = country_count.get(country, 0) + 1
        medal_count += 1
        if medal_count == 3:
            break