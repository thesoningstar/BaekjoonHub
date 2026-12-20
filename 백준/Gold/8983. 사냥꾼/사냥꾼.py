import bisect

m, n, l = map(int, input().split())

shooting_positions = list(map(int, input().split()))
shooting_positions.sort()

cnt = 0

for _ in range(n):
    x, y = map(int, input().split())

    # x가 들어갈 위치 찾기
    idx = bisect.bisect_left(shooting_positions, x)

    # 1. 오른쪽 후보 (>= x)
    if idx < m:
        right_pos = shooting_positions[idx]
        if abs(right_pos - x) + y <= l:
            cnt += 1
            continue  # 이미 맞췄으면 넘어감

    # 2. 왼쪽 후보 (<= x)
    if idx > 0:
        left_pos = shooting_positions[idx - 1]
        if abs(left_pos - x) + y <= l:
            cnt += 1

print(cnt)