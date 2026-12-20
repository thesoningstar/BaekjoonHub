import math

n, a_t, b_t, c_t = map(int, input().split())
used = n*(n+1)//2
# 빈 테이블 생성
dp = []
# 반복문으로 테이블 초기화
for i in range(n+1):
    layer = []
    for j in range(used+1):
        row = []
        for k in range(used+1):
            cell = [0] * (used+1)
            row.append(cell)
        layer.append(row)
    dp.append(layer)

if a_t > 0:
    dp[1][1][0][0] = 1
if b_t > 0:
    dp[1][0][1][0] = 1
if c_t > 0:
    dp[1][0][0][1] = 1

for i in range(2,n+1):
    used = i*(i+1)//2
    if i % 3 == 0:
        check_cnt = i // 3
        cases = math.factorial(i) // (math.factorial(i//3) ** 3)

        for a in range(used+1):
            for b in range(used+1):
                c = used - a - b
                if c < 0: continue
                if a > a_t or b > b_t or c > c_t: continue

                if a - check_cnt  >= 0 and b - check_cnt >= 0 and c - check_cnt >= 0:
                    dp[i][a][b][c] += dp[i - 1][a-check_cnt][b-check_cnt][c-check_cnt] * cases

    if i % 2 == 0:
        check_cnt = i//2
        for a in range(used+1):
            for b in range(used+1):
                c = used - a - b
                if c < 0: continue
                if a > a_t or b > b_t or c > c_t: continue

                if a - check_cnt >= 0 and b - check_cnt >= 0:
                    dp[i][a][b][c] += dp[i - 1][a - check_cnt][b-check_cnt][c]*math.comb(i, i//2)  # 조합 계산

                if a - check_cnt >= 0 and c - check_cnt >= 0:
                    dp[i][a][b][c] += dp[i - 1][a - check_cnt][b][c-check_cnt]*math.comb(i, i//2)  # 조합 계산

                if b - check_cnt >= 0 and c - check_cnt >= 0 :
                    dp[i][a][b][c] += dp[i - 1][a][b - check_cnt][c - check_cnt]*math.comb(i, i//2)  # 조합 계산

    for a in range(used+1):
        for b in range(used+1):
            c = used - a - b
            if c < 0: continue
            if a > a_t or b > b_t or c > c_t: continue
            if a - i >= 0:
                dp[i][a][b][c] += dp[i-1][a-i][b][c]
            if b - i >= 0:
                dp[i][a][b][c] +=  dp[i-1][a][b-i][c]
            if c - i >= 0:
                dp[i][a][b][c] +=  dp[i-1][a][b][c-i]


total = 0

for a in range(used+1):
    for b in range(used+1):
        c = used - a - b
        if c < 0: continue
        # print(a,b,c)
        # print(dp[n][a][b][c])
        total += dp[n][a][b][c]

print(total)



