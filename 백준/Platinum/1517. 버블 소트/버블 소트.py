def marge_sort(a, Start, end):
    if Start == end:
        return 0
    mid = (Start + end) // 2
    b = [0] * (end - Start + 1)
    ans = marge_sort(a, Start, mid) + marge_sort(a, mid + 1, end)
    i = Start
    j = mid + 1
    k = 0
    while i <= mid or j <= end:
        if i <= mid and (j > end or a[i] <= a[j]):
            b[k] = a[i]
            k += 1
            i += 1
        else:
            ans += (mid - i + 1)
            b[k] = a[j]
            k += 1
            j += 1
    for i in range(Start, end + 1):
        a[i] = b[i - Start]

    return ans


n = int(input())
a = list(map(int, input().split()))
print(marge_sort(a, 0, n - 1))