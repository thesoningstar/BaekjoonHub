def check(list_a):
    s = 0
    for i in list_a:
        s = s*10 + i

    return s

def find_min(a,b,idx,flag,num):
    if idx == len(b):
        if num == check(a):
            return 0
        return num
    ans = 0
    for i in range(0,len(b)):
        if visit_l[i]: continue
        elif idx == 0 and b[i] == 0 : continue
        elif a[idx] < b[i] and not flag:continue

        if a[idx] > b[i]:
            flag = True

        visit_l[i] = True
        ans = find_min(a,b,idx+1,flag,num*10+b[i])
        if ans!=0:
            return ans

        visit_l[i] = False

    return ans

def find_max(a,b,idx,flag,num):
    if idx == len(b):
        return num
    ans = 0
    for i in range(len(b)-1,-1,-1):
        if visit_l[i]: continue
        elif idx == 0 and b[i] == 0 : continue
        elif a[idx] > b[i] and not flag:

            continue

        if a[idx] < b[i]:
            flag = True

        visit_l[i] = True
        ans = find_max(a,b,idx+1,flag,num*10+b[i])
        if ans!=0:
            return ans

        visit_l[i] = False

    return ans

a = list(map(int,input()))
b = list(map(int,input()))
visit_l = [False]*(len(b))
b.sort(reverse=True)
res1 = find_min(a,b,0,False,0)
visit_l = [False]*(len(b))
res2 = find_max(a,b,0,False,0)

print(res2)
print(res1)
