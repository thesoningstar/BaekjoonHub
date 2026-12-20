# 방향 벡터 정의: 북(0), 동(1), 남(2), 서(3)
drc = [(-1, 0), (0, 1), (1, 0), (0, -1)]  # 행(r), 열(c)의 변화량

# 입력: 지도 크기 n x m, 초기 위치와 방향
n, m = map(int, input().split())
r, c, d = map(int, input().split())  # 초기 위치 (r, c)와 초기 방향 (d)
cnt = 0  # 청소한 칸의 개수
l = [list(map(int, input().split())) for i in range(n)]  # 지도 정보

# 시뮬레이션 시작
while True:
    # 현재 위치를 청소
    if l[r][c] == 0:
        l[r][c] = 2  # 청소한 위치를 2로 표시
        cnt += 1  # 청소한 칸 개수 증가

    f = False  # 이동 가능 여부 플래그

    # 네 방향 탐색
    for i in range(1, 5):
        # 반시계 방향으로 탐색
        t_r = r + drc[(d - i) % 4][0]  # 다음 행
        t_c = c + drc[(d - i) % 4][1]  # 다음 열

        # 이동 가능하면 이동
        if l[t_r][t_c] == 0:
            r, c = t_r, t_c  # 위치 업데이트
            d = (d - i) % 4  # 방향 업데이트
            f = True  # 이동 성공 플래그 설정
            break

    # 이동하지 못한 경우
    if not f:
        # 뒤로 이동
        r = r + drc[(d - 2) % 4][0]
        c = c + drc[(d - 2) % 4][1]

        # 뒤쪽이 벽이면 종료
        if l[r][c] == 1:
            break

# 청소한 칸 개수 출력
print(cnt)
