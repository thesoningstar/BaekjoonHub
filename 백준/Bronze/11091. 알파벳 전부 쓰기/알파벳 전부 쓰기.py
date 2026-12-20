t = int(input())

for _ in range(t):
    txt = input().lower()
    alpha_flag = [0]*26
    for i in txt:
        num = ord(i)-97
        if num < 0 or num > 25:
            continue
        alpha_flag[num] = 1

    total_cnt = sum(alpha_flag)

    if total_cnt == 26:
        print("pangram")
    else:
        print("missing",end =" ")
        for i in range(26):
            if alpha_flag[i] == 0:
                print(chr(i+97),end="")
        print()
