n, b, c = map(int, input().split())

a = list(map(int, input().split()))
a += [0, 0]  # 인덱스 i+1, i+2 접근 시 IndexError 방지

answer = 0

if b < c:
    for i in a:
        answer += i * b
else:
    for i in range(n):
        if a[i + 1] > a[i + 2]:
            two = min(a[i], a[i + 1] - a[i + 2])
            answer += (b + c) * two
            a[i] -= two
            a[i + 1] -= two

            three = min(a[i], a[i + 1], a[i + 2])
            answer += (b+2*c) * three
            a[i] -= three
            a[i + 1] -= three
            a[i + 2] -= three
        else:
            three = min(a[i], a[i + 1], a[i + 2])
            answer += (b+2*c) * three
            a[i] -= three
            a[i + 1] -= three
            a[i + 2] -= three

            two = min(a[i], a[i + 1])
            answer += (b+2*c) * two
            a[i] -= two
            a[i + 1] -= two

        answer += b * a[i]
        a[i] = 0  # a[i]는 처리되었으므로 초기화

print(answer)
