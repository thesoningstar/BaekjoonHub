burger = []
drinking = []
for i in range(3):
    burger.append(int(input()))
for i in range(2):
    drinking.append(int(input()))
burger.sort()
drinking.sort()

result = burger[0] + drinking[0] - 50

print(result)
