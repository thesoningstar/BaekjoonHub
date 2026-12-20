# [Silver II] 두 정삼각형 - 28217 

[문제 링크](https://acmicpc.net/problem/28217) 

### 성능 요약

메모리: 113112 KB, 시간: 124 ms, 언어: PyPy3, 점수: 100점

### 분류

구현

### 제출 일자

2023년 07월 22일 10:36:45

### 문제 설명

<p>첫 번째 줄에는 $1$개의 수를, 두 번째 줄에는 $2$개의 수를, $\dots$, $N$번째 줄에는 $N$개의 수를 아래 그림과 같이 배치한 정삼각형 $A$, $B$가 주어진다. 각 위치에 있는 수는 $0$ 또는 $1$이다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/503aaf1e-f7b0-4663-9011-847953a734b3/-/preview/" style="width: 261px; height: 149px;"></p>

<p>당신은 정삼각형을 시계방향 또는 반시계 방향으로 $120^◦$ 회전시키거나 좌우로 대칭시킬 수 있다.</p>

<p>예를 들어, 위 그림의 정삼각형 $A$를 회전시켜서 얻을 수 있는 정삼각형들은 다음과 같다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/2f5086f7-0941-4448-bd6a-a0cd9bd5c9b2/-/preview/" style="width: 261px; height: 122px;"></p>

<p>$A$를 대칭시켜서 얻을 수 있는 정삼각형은 다음과 같다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/f7057e8a-b2f3-40ba-a3e5-44545be6190f/-/preview/" style="width: 261px; height: 224px;"></p>

<p>두 정삼각형의 차이는 두 정삼각형을 겹쳤을 때 값이 다른 위치의 개수이다.</p>

<p>예를 들어, 정삼각형 $A$와 $B$를 겹쳐보면, 두 번째 줄에서 가장 왼쪽, 세 번째 줄에서 가장 왼쪽과 오른쪽에 있는 수들이 다르므로, $A$와 $B$의 차이는 $3$이 된다.</p>

<p>반면에, $A$를 반시계 방향으로 $120^◦$ 회전시킨 삼각형(두 번째 그림에서 오른쪽 삼각형)과 $B$를 겹쳐보면 세 번째 줄에서 왼쪽에서 두 번째에 있는 수들만 다르므로, 이때 정삼각형의 차이는 $1$이 된다.</p>

<p>정삼각형 $A$와 $B$가 주어진다. 당신은 $A$를 원하는 만큼 회전시키고 대칭시킬 수 있다. 물론 $A$를 회전시키거나 대칭시키지 않아도 된다. 또한, 회전시키거나 대칭시킬 수 있는 횟수에는 제한이 없다.</p>

<p>위와 같이 $A$를 회전시키거나 대칭시켜 $B$와 차이가 최소로 나게 하자. 이때 차이가 얼마인지 구하시오.</p>

### 입력 

 <p>첫 번째 줄에 $A$, $B$의 크기 $N$이 주어진다.</p>

<p>두 번째 줄부터 $N + 1$번째 줄까지, $A$의 각 위치에 있는 수들이 주어진다.</p>

<p>$i + 1$ ($1 ≤ i ≤ N$)번째 줄에는 $A$의 $i$번째 줄에 있는 $i$개의 정수가 왼쪽부터 공백을 사이에 두고 순서대로 주어진다.</p>

<p>$N + 2$번째 줄부터 $2N + 1$번째 줄까지, $B$의 각 위치에 있는 수들이 주어진다.</p>

<p>$i + N + 1$ ($1 ≤ i ≤ N$)번째 줄에는 $B$의 $i$번째 줄에 있는 $i$개의 정수가 왼쪽부터 공백을 사이에 두고 순서대로 주어진다.</p>

### 출력 

 <p>첫 번째 줄에 $A$를 원하는 만큼 회전, 대칭시켜서 얻을 수 있는 $B$와의 차이의 최솟값을 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>5</td><td class="subtask-body"><p>$A$에 배치되어 있는 모든 수들이 같다. 다시 말해 $A$에는 모두 $0$이 쓰여 있거나, 모두 $1$이 쓰여 있다.</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>10</td><td class="subtask-body"><p>$N ≤ 2$</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>40</td><td class="subtask-body"><p>$A$를 회전시킨 경우만 고려해도 정답을 찾을 수 있다.</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>45</td><td class="subtask-body"><p>추가 제한 없음.</p>
</td></tr></tbody></table></div>

