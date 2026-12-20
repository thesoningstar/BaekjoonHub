from itertools import combinations

n, k = map(int, input().split())
numbers = range(1, n + 1)  # 1부터 n까지의 숫자

# 0개부터 n개까지 뽑는 모든 조합 생성 (뽑힌 칸 = M)
all_combi = []
for r in range(0, len(numbers) + 1):
    all_combi.extend(combinations(numbers, r))

# nums[x][y][z] : x=M, y=O, z=O 인 움직임 개수 (y<z로 통일)
nums = [[[0]*21 for _ in range(21)] for _ in range(21)]

for _ in range(k):
    x, y, z = map(int, input().split())
    if y > z:
        y, z = z, y
    nums[x][y][z] += 1

max_cnt = {}

for n_lst in all_combi:
    o_lst = [i for i in numbers if i not in n_lst]   # 뽑히지 않은 칸 = O
    cnt = 0
    for i in n_lst:                          # M인 칸 하나
        for a in range(len(o_lst)):          # O인 칸 두 개
            for b in range(a + 1, len(o_lst)):
                cnt += nums[i][o_lst[a]][o_lst[b]]

    if cnt in max_cnt:
        max_cnt[cnt] += 1
    else:
        max_cnt[cnt] = 1

res_max = max(list(max_cnt.keys()))
res_cnt = max_cnt[res_max]

print(res_max, res_cnt)