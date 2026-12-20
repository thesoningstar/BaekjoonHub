n = int(input())

l1 = input()
l2 = input()

cnt1 = l1.count("w")
cnt2 = l2.count("w")

if l1 == l2:
    print("Good")
elif cnt1 < cnt2:
    print("Manners maketh man")
elif cnt1 > cnt2:
    print("Oryang")
else:
    print("Its fine")