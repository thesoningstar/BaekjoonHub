n = int(input())

ball_list = []
possibility = []

for i in range(n):
    ball_list.append(int(input()))

t = ball_list[0]
cnt = 1

for i in range(1,n):
    if ball_list[i] == t:
        cnt +=1
        if cnt == 3:
            possibility.append(i)
    else:
        t = ball_list[i]
        cnt = 1


def pangpang(l,idx,ball_color):

    if idx == -1 or idx == len(l):
        # 첫번째가 터진다면 예외처리
        # 마지막이 터진다면 예외처리
        return 0
    #아니면 투포인터진행
    temp = [l[idx],idx]
    l[idx] = ball_color

    cnt = 0
    high = idx
    low = idx
    streak = 1
    while True:
        # print(high , low)
        f0,f1 = False,False

        if high > 0:
            if ball_color == l[high-1]:
                streak +=1
                high -=1
            else:
                f0 = True
        else:
            f0 = True

        if low < len(l)-1:
            if ball_color == l[low+1]:
                streak += 1
                low +=1
            else:
                f1 = True
        else:
            f1 = True
        #한 쪽이 끝에 도달했을 경우
        if f0 and f1 and (high == 0 or low == len(l)-1) :
            if streak > 3:
                cnt += streak
            l[temp[1]] = temp[0]
            return cnt
        # 양쪽 플레그 확인, 다음 과정이 가능한지 체크
        elif f0 and f1:
            if l[high-1] == l[low+1] and streak >3:
                cnt+=streak
                streak = 0
                ball_color = l[high-1]
            else:
                if streak >3:
                    cnt+=streak
                l[temp[1]] = temp[0]
                return cnt


small = n
for i in possibility:
    small = min(small,n-pangpang(ball_list,i-3,ball_list[i]))
    small = min(small,n-pangpang(ball_list,i+1,ball_list[i]))

print(small)




