n, k = map(int, input().split())
lst = list(map(int, input().split()))

multitap = []
idx = 0

#초기값 세팅
while len(multitap) < n and idx != k:
    if lst[idx] not in multitap:
        multitap.append(lst[idx])
    idx += 1

cnt = 0

for i in range(idx, k):
    if lst[i] not in multitap:
        cnt += 1
        ### 어떤 멀티탭의 플러그를 뽑을 까나 ~~~
        dis_l = []
        for j in range(n):
            plug, idx = multitap[j], j
            distance = 999

            for m in range(i, k):
                if plug == lst[m]:
                    distance = m
                    break
            dis_l.append([distance, idx])

        dis_l.sort(reverse=True)
        remove_idx = dis_l[0][1]
        multitap[remove_idx] = lst[i]

print(cnt)



