a, b = input().split()


big = int(a.replace("5","6")) + int(b.replace("5","6"))
small = int(a.replace("6","5")) + int(b.replace("6","5"))


print(small, big)
