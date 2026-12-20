def find_min_d():
    # x - y 기준으로 최소값을 가진 점
    left_point = min(lst, key=lambda p: p[0] - p[1])
    # x + y 기준으로 최대값을 가진 점
    right_point = max(lst, key=lambda p: p[0] + p[1])
    # y 좌표의 최소값
    down = min(lst, key=lambda p: p[1])[1]

    left_x, lefty = left_point
    right_x, righty = right_point

    x1 = left_x - abs(down - lefty)
    x2 = right_x + abs(down - righty)

    return abs(x2 - x1)


n = int(input())
lst = [list(map(int, input().split())) for _ in range(n)]

ans1 = find_min_d()

# y 좌표 반전 후 다시 계산
for i in range(n):
    lst[i][1] *= -1
ans2 = find_min_d()

res = min(ans1, ans2)
print(res)
