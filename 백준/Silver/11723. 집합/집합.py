import sys
n = int(input().strip())
s = 0

for i in range(n):
    cmd = sys.stdin.readline().strip().split()
    if cmd[0] == 'add':
        s |= (1 << (int(cmd[1]) - 1))
    elif cmd[0] == 'remove':
        s &= ~(1 << (int(cmd[1]) - 1))
    elif cmd[0] == 'check':
        if s & (1 << (int(cmd[1]) - 1)):
            print(1)
        else:
            print(0)
    elif cmd[0] == 'toggle':
        s ^= (1 << (int(cmd[1]) - 1))
    elif cmd[0] == 'all':
        s = (1 << 20) - 1
    elif cmd[0] == 'empty':
        s = 0
