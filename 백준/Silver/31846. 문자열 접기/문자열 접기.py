def find_cnt(s):
    cnt_l = []

    # print(s)
    for i in range(0,len(s)-1):
        l = i
        r = i+1
        cnt = 0
        while l >= 0 and r <= len(s)-1:
            if s[l] == s[r]:
                cnt += 1
            l -=1
            r +=1
        cnt_l.append(cnt)
    # print(cnt_l)
    return max(cnt_l)

n = int(input())
s = input()
q = int(input())
l = []

for i in range(q):
    start, end = map(int, input().split())
    temp_str = s[start-1:end]

    result = find_cnt(temp_str)
    print(result)
