def find_sequence(l):
    small = 600
    for i in range(len(l)-1):
        for j in range(i+1,len(l)):
            d = l[j] - l[i] 
            if d % (j-i) !=0:
                continue
            cnt = 0
            d = d//(j-i) # 등차 값
            cur_d = l[i] - d*i # 현재 값
            for k in range(len(l)):
                if l[k] != cur_d:
                    cnt+=1
                cur_d += d
            small = min(cnt,small)
    return small


n = int(input())

l= list(map(int,input().split()))

result = find_sequence(l)

print(result)