def sol():
    k = int(input())
    n = list(input())
    zoro_s_cnt = 0
    one_s_cnt = 0
    one_e_cnt = 0
    start_idx = -1

    for i in range(len(n)):
        if n[i] == '1':
            start_idx = i
            break

    if start_idx == -1:
        return "0"

    for i in range(start_idx, len(n)):
        if n[i] == "1":
            if zoro_s_cnt == 0:
                one_s_cnt += 1
            else:
                one_e_cnt += 1
        else:
            if one_s_cnt != 0 and one_e_cnt == 0:
                zoro_s_cnt += 1
            if one_e_cnt != 0:
                break
    if zoro_s_cnt == 0 and start_idx!=0:
        return "".join(n[start_idx:])
    elif zoro_s_cnt == 0:
        n[-1] = "0"
        return "".join(n[start_idx:])

    change_cnt = len(n) - start_idx - one_s_cnt
    if one_s_cnt <= zoro_s_cnt:
        s2 = n[start_idx:start_idx+change_cnt]
        for i in range(change_cnt):
            s_idx = start_idx + one_s_cnt+i
            if n[s_idx] != s2[i]:
                n[s_idx] = "1"
            else:
                n[s_idx] = "0"
        return "".join(n[start_idx:])
    else:
        available_one = one_s_cnt - zoro_s_cnt
        s2 = n[start_idx+one_s_cnt -zoro_s_cnt:start_idx+one_s_cnt -zoro_s_cnt+change_cnt]
        for i in range(change_cnt):
            s_idx = start_idx + one_s_cnt+i
            if n[s_idx] != s2[i]:
                n[s_idx] = "1"
            else:
                n[s_idx] = "0"
        return "".join(n[start_idx:])



t = int(input())


for _ in range(t):
    print(sol())