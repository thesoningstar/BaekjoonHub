t = int(input())

for _ in range(t):
    t = input()
    num_idx = 0
    for i in range(len(t)):
        if t[i] != "!":
            num_idx = i
            break

    state =  (t[num_idx] != "0")

    af_cnt = num_idx
    bf_cnt = len(t) - num_idx - 1

    if bf_cnt > 0:
        state = True

    if af_cnt % 2 == 1:
        state = not(state)

    print(int(state))


