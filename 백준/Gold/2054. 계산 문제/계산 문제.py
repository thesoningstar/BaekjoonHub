def recur_ex(s,a,idx):
    if len(a) == idx:
        if 2000 == eval(s):
            print(s)
        return
    #수식 다음에 나온 0은 따로 처리.

    recur_ex(s + "*" + a[idx], a, idx + 1)
    recur_ex(s + "+" + a[idx], a, idx + 1)
    recur_ex(s + "-" + a[idx], a, idx + 1)
    if idx >= 2:
        if s[-2] in "*+-" and s[-1] == "0":
            return
    recur_ex(s + a[idx], a, idx + 1)

a = input()
recur_ex(a[0],a,1)