n = int(input())

for T in range(n):
    q = input()
    m_idx = len(q)//2 
    if q[m_idx-1] == q[m_idx]:
        print("Do-it")
    else:
        print("Do-it-Not")