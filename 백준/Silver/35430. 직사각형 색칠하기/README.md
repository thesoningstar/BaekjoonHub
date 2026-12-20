# [Silver II] 직사각형 색칠하기 - 35430 

[문제 링크](https://acmicpc.net/problem/35430) 

### 성능 요약

메모리: 109544 KB, 시간: 92 ms, 언어: PyPy3, 점수: 100점

### 분류

애드 혹, 해 구성하기, 수학

### 제출 일자

2026년 04월 08일 18:03:51

### 문제 설명

<p>2차원 좌표평면 위에 왼쪽 아래 꼭짓점이 $(0,0)$, 오른쪽 위 꼭짓점이 $(N,M)$인 직사각형이 주어진다. 다음 시행을 여러 번 반복하여 이 직사각형의 일부를 색칠할 수 있다.</p>

<ul>
<li>좌표평면 위의 두 격자점 $A(x_1, y_1)$, $B(x_2, y_2)$를 골라, $A$를 왼쪽 아래 꼭짓점으로 하고 $B$를 오른쪽 위 꼭짓점으로 하는 직사각형 영역을 색칠한다. ($x_1, y_1, x_2, y_2$는 정수; $0\le x_1&lt;x_2\le N$; $0\le y_1&lt;y_2\le M$)</li>
<li>단, 새로 색칠하려는 직사각형의 내부에 이미 색칠된 영역이 있어서는 안 된다. 직사각형의 경계는 직사각형의 내부로 보지 않는다.</li>
</ul>

<p>민재는 총 색칠된 넓이가 $X$가 되도록 하고 싶다. $N$, $M$, $X$가 주어질 때, 최소 횟수의 시행으로 직사각형을 색칠해 보자.</p>

### 입력 

 <p>첫 번째 줄에 정수 $N$, $M$, $X$가 공백으로 구분되어 주어진다.</p>

### 출력 

 <p>첫 번째 줄에 총 색칠된 넓이가 $X$가 되도록 하는 최소 시행 횟수 $K$를 출력한다.</p>

<p>두 번째 줄부터 $K$개 줄에 걸쳐 $A(x_1, y_1)$와 $B(x_2, y_2)$의 좌표를 $x_1, y_1, x_2, y_2$ 순으로 공백으로 구분하여 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>17</td><td class="subtask-body"><p>$X$는 $N$의 배수</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>23</td><td class="subtask-body"><p>$N, M \le 1\,000$</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>60</td><td class="subtask-body"><p>추가 제약 조건 없음</p>
</td></tr></tbody></table></div>

