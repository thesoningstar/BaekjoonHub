import sys



n = int(sys.stdin.readline())

l = []

for i in range(n):
    t = float(sys.stdin.readline())
    l.append(t)

l.sort()


for i in l[:7]:
    print("%.3f"%i)
