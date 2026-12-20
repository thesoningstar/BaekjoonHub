a,b,n = map(int, input().split())

lst = [int(input()) for i in range(n-1)]

odd_prefix = [0]
young_prefix = [0]
lst.append(0)
for i in range(n):
    if i % 2 == 0:
        odd_prefix.append(odd_prefix[-1] + lst[i])
    else:
        young_prefix.append(young_prefix[-1] + lst[i])

high1 = 10**10

cnt = 0

for i in range(n):
    # if i!=0 and lst[i] == lst[i-1]:continue
    low1 = lst[i] + 1
    young_af = young_prefix[i//2]
    odd_af = odd_prefix[(i+1)//2]
    young_total = young_af + odd_prefix[-1] - odd_af
    odd_total = odd_af + young_prefix[-1] - young_af

    if i % 2 == 0:
        #형이 선물을 가져간다. 확정
        d = odd_total - young_total
        low2 = a-d
        high2 = b-d

    else:
        d = odd_total - young_total
        low2 = -(b-d)
        high2 = -(a-d)

    low = max(low1, low2)
    high = min(high1, high2)

    if low <= high:
        cnt += high - low + 1

    high1 = lst[i]

print(cnt)