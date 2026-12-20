n = int(input())

pw = list(input().split())

zero = []
numbers = []
for i in pw:
    if i[0] == "0":
        zero.append(i)
    else:
        numbers.append(i)

if numbers == []:
    print("INVALID")

else:
    reselt = ""

    for i in range(len(numbers)-1):
        for j in range(len(numbers)-i-1):
            if numbers[j]+numbers[j+1] > numbers[j+1]+numbers[j]:
                numbers[j],numbers[j+1] = numbers[j+1],numbers[j]
    for i in range(len(zero)-1):
        for j in range(len(zero)-i-1):
            if zero[j]+zero[j+1] > zero[j+1]+zero[j]:
                zero[j],zero[j+1] = zero[j+1],zero[j]
    t= ""
    for i in zero:
        t += i
    idx = 0
    for i in range(1,len(numbers)):
        if numbers[idx]+t+numbers[i] > numbers[i] + t +numbers[idx]:
            idx = i
    head = numbers[idx]
    del numbers[idx]
    reselt += head + t
    for i in numbers:
        reselt += i

    print(reselt)