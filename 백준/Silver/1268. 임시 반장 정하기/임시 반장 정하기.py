n = int(input())  # 학생 수
lst = []  # 각 학생의 반 정보

# 학생별 반 정보 입력받기
for _ in range(n):
    row = list(map(int, input().split()))
    lst.append(row)

max_friends = 0  # 최대 친구 수
leader = 1       # 임시 반장

# 학생 i번을 기준으로 친구 수를 세기
for i in range(n):
    friend_count = 0  # 친구 수 초기화
    for j in range(n):
        if i == j:
            continue  # 자기 자신은 건너뛴다
        # 5년 동안 한 번이라도 같은 반이면 친구
        for k in range(5):  # 0~4년차 (1~5학년)
            if lst[i][k] == lst[j][k]:
                friend_count += 1
                break  # 한 번만 같으면 친구니까 멈춤
    # 친구 수가 가장 많은 학생 찾기
    if friend_count > max_friends:
        max_friends = friend_count
        leader = i + 1  # 학생 번호는 1부터 시작

print(leader)  # 임시 반장 출력
