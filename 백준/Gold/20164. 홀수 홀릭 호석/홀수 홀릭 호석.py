
def count_odd(num):
    cnt = 0
    while num != 0:
        if num % 2 == 1:
            cnt += 1
        num //= 10
    return cnt

def recur(num, cnt):
    t = str(num)
    n = len(t)
    k = count_odd(num)
    cnt += k
    if n == 1:
        result.append(cnt)
        return
    elif n == 2:
        a1 = t[0]
        a2 = t[1]
        new_n = int(a1)+int(a2)
        recur(new_n, cnt)
    for i in range(1,n-1):
        for j in range(i+1,n):
            a1 = t[:i]
            a2 = t[i:j]
            a3 = t[j:]
            new_n = int(a1) + int(a2) + int(a3)
            recur(new_n, cnt)


n = int(input())
result = []

recur(n,0)

print(min(result), max(result))