def check_lucky(n):
    n = str(n)
    l = ["2","0","2","3"]
    idx = 0
    for i in n:
        if l[idx] == i:
            idx += 1
        if idx == 4: break

    if idx == 4:
        return True
    else:
        return False


n = int(input())


cnt = 0
for i in range(1,n+1):
    if check_lucky(i):
        cnt += 1
        
print(cnt)