n = int(input())

n %= 7

if n in [0,2]:
    print("CY")
else:
    print("SK")