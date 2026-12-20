r, c = map(int, input().split())

l = [list(map(int,list(input()))) for i in range(r)]
r_upper_diagonal_prefix_sums = [[0] * c for i in range(r)]
l_upper_diagonal_prefix_sums = [[0]*c for i in range(r)]

r_lower_diagonal_prefix_sums = [[0] * c for i in range(r)]
l_lower_diagonal_prefix_sums = [[0] * c for i in range(r)]

for i in range(r-1,-1,-1):
    for j in range(c):
        if j == 0 or i == r - 1:
            r_upper_diagonal_prefix_sums[i][j]= l[i][j]
            continue
        if l[i][j] == 0:
            continue
        r_upper_diagonal_prefix_sums[i][j] = r_upper_diagonal_prefix_sums[i + 1][j - 1] + l[i][j]
for i in range(r-1,-1,-1):
    for j in range(c):
        if j == c-1 or i == r - 1:
            l_upper_diagonal_prefix_sums[i][j]= l[i][j]
            continue
        if l[i][j] == 0:
            continue
        l_upper_diagonal_prefix_sums[i][j] = l_upper_diagonal_prefix_sums[i + 1][j + 1] + l[i][j]

for i in range(r):
    for j in range(c):
        if l[i][j] == 0 :
            continue
        if i == 0:
            r_lower_diagonal_prefix_sums[i][j] = 1
            l_lower_diagonal_prefix_sums[i][j] = 1
        else:
            if j != 0:
                r_lower_diagonal_prefix_sums[i][j] = r_lower_diagonal_prefix_sums[i-1][j-1] + l[i][j]
            else:
                r_lower_diagonal_prefix_sums[i][j] = l[i][j]
            if j != c-1:
                l_lower_diagonal_prefix_sums[i][j] = l_lower_diagonal_prefix_sums[i-1][j+1] + l[i][j]
            else:
                l_lower_diagonal_prefix_sums[i][j] = l[i][j]


upper_dp = [[0]*c for i in range(r)]
lower_dp = [[0]*c for i in range(r)]
for i in range(r):
    for j in range(c):
        upper_dp[i][j] = min(r_upper_diagonal_prefix_sums[i][j],l_upper_diagonal_prefix_sums[i][j])
for i in range(r):
    for j in range(c):
        lower_dp[i][j] = min(r_lower_diagonal_prefix_sums[i][j],l_lower_diagonal_prefix_sums[i][j])


# print(*upper_dp,sep = "\n")
# print()
# print(*lower_dp,sep = "\n")

ans_l = []

for i in range(r):
    for j in range(c):
        k = upper_dp[i][j]
        while k != 0:
            distence = k*2-2
            if i+distence >= r :
                k -= 1
                continue
            if lower_dp[i+distence][j] >= k:
                break
            k -= 1
        ans_l.append(k)



res = max(ans_l)

print(res)
#
