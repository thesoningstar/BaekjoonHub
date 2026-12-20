n = int(input())

state = input()

k = int(input())

if state == "annyong":
    if k % 2 == 1:
        pass
    else:
        if k == n:
            k -= 1
        else:
            k += 1
else:
    if k % 2 == 0:
        pass
    else:
        if k == n:
            k -= 1
        else:
            k += 1

print(k)