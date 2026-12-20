n = int(input())
l = list(map(int,input().split()))

pair = []

pair.append([l[0],l[-1]])
pair.append([l[1],l[-2]])
pair.append([l[2],l[-3]])
pair[0].sort()
pair[1].sort()
pair[2].sort()
dice_one = min(pair[0][0],pair[1][0],pair[2][0])
dice_two = pair[0][0]+pair[1][0]+pair[2][0] - max(pair[0][0],pair[1][0],pair[2][0])
dice_tree = pair[0][0]+pair[1][0]+pair[2][0]


if n == 1:
    total = sum(l) - max(l)
    print(total)
else:
    total = 0
    total += dice_tree*4
    total += dice_two*4 + dice_two*(n-2)*8
    total += dice_one*(n-2)*(n-2)*5 + dice_one*(n-2)*4
    print(total)