def lower_bound(cur_pos):
    high = len(trash_locations) - 1
    low = 0
    ans = -1
    while low <= high:
        mid = (low + high)//2
        if trash_locations[mid] > cur_pos:
            ans = mid
            high = mid - 1
        else:
            low = mid + 1
    return ans
def upper_bound(cur_pos):
    high = len(trash_locations)-1
    low = 0
    ans = -1
    while low <= high:
        mid = (high+low)//2
        if trash_locations[mid] < cur_pos:
            ans = mid
            low = mid + 1
        else:
            high = mid - 1
    return ans


n = int(input())
trash_locations = []
cur_pos = 0
total_distance = 0

for _ in range(n):
    query = list(map(int,input().split()))#쿼리 입력
    if len(query) == 2:#1번 퀴리, 쓰레기를 버린다
        trash_locations.append(query[1])
    else:#2번쿼리 근성씨 일할 시간
        if not trash_locations:continue
        trash_locations.sort()#정렬, 탐색하기 위한 기초1
        right = lower_bound(cur_pos)
        left  = upper_bound(cur_pos)
        if left == -1:
            d1 = abs(cur_pos - trash_locations[-1])
            total_distance += d1
            cur_pos = trash_locations[-1]
        elif right == -1:
            d1 = abs(cur_pos - trash_locations[0])
            total_distance += d1
            cur_pos = trash_locations[0]
        else:
            while left >= 0 or right <= len(trash_locations)-1:
                if left < 0:
                    d1 = abs(cur_pos - trash_locations[-1])
                    total_distance += d1
                    cur_pos = trash_locations[-1]
                    break
                elif right > len(trash_locations) - 1:
                    d1 = abs(cur_pos - trash_locations[0])
                    total_distance += d1
                    cur_pos = trash_locations[0]
                    break
                else:
                    d1 = abs(cur_pos - trash_locations[left])
                    d2 = abs(cur_pos - trash_locations[right])
                    if d1 <= d2:
                        total_distance += d1
                        cur_pos = trash_locations[left]
                        left-=1
                    else:
                        total_distance += d2
                        cur_pos = trash_locations[right]
                        right+=1
        trash_locations = []

print(total_distance)

