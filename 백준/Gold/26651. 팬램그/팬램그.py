def make_pam(k):
    # print(k)
    k = int(k**0.5)
    t = ""
    for i in range(1,25):
        t += chr(ord("A")+i)
    a_f = "A"*k
    b_f = "Z"*k
    print(a_f,t,b_f,sep="",end="")
    return k*k


x = int(input())
if x == 0:
    print("A")
else:
    while x != 0:
        x -= make_pam(x)
