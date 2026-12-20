import sys
input = sys.stdin.readline

n, q = map(int, input().split())
a = list(map(int, input().split()))

# x ≤ 10^9 < 2^30 이므로 앞쪽 31개 묶음만 보면 충분
m = min(n, 31)
c = a[:m]

# 1단계: 묶음 가격 다듬기 (작은 묶음 2개로 사는 게 더 싸면 그 가격으로)
for i in range(1, m):
    c[i] = min(c[i], 2 * c[i - 1])

out = []
for _ in range(q):
    x = int(input())
    cost = 0                  # 지금까지 산 비용
    ans = float('inf')        # 답 후보 중 최솟값

    # 2단계: 큰 묶음부터 그리디
    for i in range(m - 1, -1, -1):
        size = 1 << i         # i번 묶음 크기 = 2^i 통
        cnt = x // size       # 이 묶음이 몇 개 들어가는지
        cost += cnt * c[i]
        x -= cnt * size

        # 3단계: 남은 양을 이 묶음 하나로 덮는 경우도 후보
        if x > 0:
            ans = min(ans, cost + c[i])
        else:
            ans = min(ans, cost)

    out.append(ans)

print('\n'.join(map(str, out)))