ans = int(input())
for i in range(9):
    t = int(input())
    if abs(100-ans) >= abs(100-(ans+t)):
        ans += t
    else:
        break

print(ans)