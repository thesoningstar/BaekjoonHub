# [Gold IV] 가로등 - 32069 

[문제 링크](https://acmicpc.net/problem/32069) 

### 성능 요약

메모리: 215224 KB, 시간: 364 ms, 언어: PyPy3, 점수: 100점

### 분류

너비 우선 탐색, 자료 구조, 그래프, 그래프 탐색, 그리디, 집합과 맵

### 제출 일자

2024년 07월 18일 15:13:57

### 문제 설명

<p>수직선 도로 위에 $N$ 개의 가로등이 켜져 있다. 각 가로등의 위치는 왼쪽부터 차례대로 $A_1 &lt; \cdots &lt; A_N$로 나타낼 수 있다.</p>

<p>위치 $x$의 어두운 정도를, 그 위치로부터 가장 가까운 가로등까지의 거리로 정의하자. 이는 $N$ 개의 수 $| A_1 - x |, \cdots, | A_N - x |$ 중에서 가장 작은 값과 같다. 여기서, $| \cdot |$는 절댓값 기호로, $y \ge 0$이면 $|y| := y$, $y &lt; 0$이면 $|y| := -y$이다.</p>

<p>예를 들어, $N = 3$ 개의 가로등이 차례대로 $A_1 = 1$, $A_2 = 4$, $A_3 = 8$에 위치한다면, $0$부터 $10$까지 각 정수 위치의 어두운 정도는 다음과 같다.</p>

<table class="table table-bordered">
<thead>
<tr>
<th>위치</th>
<th>$0$</th>
<th>$1$</th>
<th>$2$</th>
<th>$3$</th>
<th>$4$</th>
<th>$5$</th>
<th>$6$</th>
<th>$7$</th>
<th>$8$</th>
<th>$9$</th>
<th>$10$</th>
</tr>
</thead>
<tbody>
<tr>
<td>어두운 정도</td>
<td>$1$</td>
<td>$0$</td>
<td>$1$</td>
<td>$1$</td>
<td>$0$</td>
<td>$1$</td>
<td>$2$</td>
<td>$1$</td>
<td>$0$</td>
<td>$1$</td>
<td>$2$</td>
</tr>
<tr>
<td>가로등이 있는가?</td>
<td> </td>
<td>○</td>
<td> </td>
<td> </td>
<td>○</td>
<td> </td>
<td> </td>
<td> </td>
<td>○</td>
<td> </td>
<td> </td>
</tr>
</tbody>
</table>

<p>$x = 0$부터 $x = L$까지 $L+1$ 개의 정수 위치의 어두운 정도를 모두 계산했을 때, 가장 작은 값부터 $K$ 번째로 작은 값까지 차례대로 출력하는 프로그램을 작성하라.</p>

### 입력 

 <p>첫 줄에 세 정수 $L$, $N$, $K$가 공백으로 구분되어 차례대로 주어진다.</p>

<p>그다음 줄에 $N$ 개의 정수 $A\_1, \cdots, A\_N$이 공백으로 구분되어 차례대로 주어진다.</p>

### 출력 

 <p>첫 줄부터 $K$ 개의 줄에 걸쳐 답을 출력한다. 이 중 $i$ 번째 줄에는 $i$ 번째로 작은 어두운 정도의 값을 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>10</td><td class="subtask-body"><p>$N = 1$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>20</td><td class="subtask-body"><p>$N \le 2\,500$, $L \le 2\,500$</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>15</td><td class="subtask-body"><p>$2 \le N$. $N-1$은 $L$을 나눈다. $A_i = \frac{L}{N - 1} \times (i - 1)$</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>20</td><td class="subtask-body"><p>$L \le 5\,000\,000$</p>
</td></tr><tr data-subtask-id="5"><td>5</td><td>35</td><td class="subtask-body"><p>추가 제약 조건 없음.</p>
</td></tr></tbody></table></div>

