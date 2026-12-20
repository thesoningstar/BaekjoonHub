import math

# 입력
N = int(input())
villages = [tuple(map(int, input().split())) for _ in range(N)]

# 1번 마을 좌표
x1, y1 = villages[0]

# N번 마을 좌표
x2, y2 = villages[-1]

# 유클리드 거리 계산
distance = math.hypot(x2 - x1, y2 - y1)

# 소수점 10자리까지 출력
print(distance)
