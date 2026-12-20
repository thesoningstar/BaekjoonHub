n = int(input())
lst = list(map(int, input().split()))

prefix_even = [0]
prefix_odd  = [0]

for i in range(n):
    if i % 2 == 0:
        prefix_even.append(prefix_even[-1] + lst[i])
    else:
        prefix_odd.append(prefix_odd[-1] + lst[i])
ans = []
ans.append(prefix_even[-1])
for i in range(n):
    if i % 2 == 0:
        af = prefix_even[(i)//2]
        bf = prefix_odd[-1] - prefix_odd[(i)//2]
        ans.append(af + bf)
    else:
        af = prefix_even[(i+1)//2]
        bf = prefix_odd[-1] - prefix_odd[(i+1)//2-1] - lst[-1]
        ans.append(af + bf)

res = max(ans)
print(res)
