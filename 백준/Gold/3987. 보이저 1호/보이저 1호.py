def simulate(start_dir, start_pos):
    drc = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # 상, 우, 하, 좌
    r, c = start_pos
    d = start_dir
    time = 0

    while True:
        time += 1
        if time > m*n*2:return 987654321
        r += drc[d][0]
        c += drc[d][1]
        # 그리드 밖으로 나갔거나 'C'를 만났을 경우 종료
        if r < 0 or r >= n or c < 0 or c >= m or grid[r][c] == "C":
            break
        # 거울에 따른 방향 전환
        if grid[r][c] == "/" or grid[r][c] == "\\":
            if grid[r][c] == "/" and d in [0,2] or grid[r][c] == "\\" and d in [1,3]:
                d = (d+1)%4
            else:
                d = (d-1)%4
    return time


# 입력 처리
n, m = map(int, input().split())  # 그리드 크기
grid = []
for i in range(n):
    temp = input()# 그리드 입력
    grid.append(temp)

start_r, start_c = map(int, input().split())  # 시작 위치
start_r -= 1  # 0 기반 인덱스로 변환
start_c -= 1

# 각 방향에 대해 시간 계산
directions = ["U", "R", "D", "L"]  # 상, 우, 하, 좌
best_time = -1
best_dir = -1

for d in range(4):
    time = simulate( d, (start_r, start_c))
    if time > best_time:
        best_time = time
        best_dir = d
# 출력
if best_time == 987654321:
    print(directions[best_dir])
    print("Voyager")
else:
    print(directions[best_dir])
    print(best_time)
