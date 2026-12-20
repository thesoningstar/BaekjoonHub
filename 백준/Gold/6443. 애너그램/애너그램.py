def dfs(m_word, depth, n):
    if depth == n:
        print(m_word)
        return
    
    for i in range(n):
        if visit[i] or m_word + word[i] in d:
            continue

        visit[i] = True
        d[m_word+word[i]] = True
        dfs(m_word+word[i],depth+1,n)
        visit[i] = False

t = int(input())
for _ in range(t):
    word = list(input())
    word.sort()
    n = len(word)
    d = {}
    visit = [False]*(len(word))
    dfs("",0,n)

