def sol():
    cmd = list(input())
    if len(cmd) != 7:
        print(0)
    elif cmd[0]==cmd[1]==cmd[4]and cmd[2] == cmd[3] == cmd[5] == cmd[6] and cmd[0] != cmd[2]:
        print(1)
    else:
        print(0)

t = int(input())

for _ in range(t):
    sol()