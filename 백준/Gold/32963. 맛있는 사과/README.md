# [Gold IV] 맛있는 사과 - 32963 

[문제 링크](https://acmicpc.net/problem/32963) 

### 성능 요약

메모리: 170404 KB, 시간: 864 ms, 언어: PyPy3, 점수: 100점

### 분류

이분 탐색, 오프라인 쿼리, 정렬

### 제출 일자

2025년 02월 12일 20:37:28

### 문제 설명

<p>$1$번부터 $N$번까지 $N$개의 사과가 있습니다. $i$번 사과의 맛은 $t_i$, $i$번 사과의 크기는 $s_i$입니다.</p>

<p>여러분은 $Q$개의 질문에 답해야 합니다. 질문으로 정수 $p$가 주어지면, 맛 $t_i$가 $p$ 이상인 사과 중 크기 $s_i$가 가장 큰 사과의 개수를 출력해야 합니다. 조건에 해당하는 사과가 존재하지 않을 경우, 0을 출력합니다.</p>

### 입력 

 <p>첫 번째 줄에 사과의 개수 $N$과 질문의 개수 $Q$가 공백으로 구분되어 주어집니다.</p>

<p>두 번째 줄에 각 사과의 맛을 나타내는 정수 $t_1$, $t_2$, $\dots$, $t_N$이 공백으로 구분되어 주어집니다.</p>

<p>세 번째 줄에 각 사과의 크기를 나타내는 정수 $s_1$, $s_2$, $\dots$, $s_N$이 공백으로 구분되어 주어집니다.</p>

<p>다음 $Q$개 줄에 걸쳐 질문으로 정수 $p$가 한 줄에 하나씩 주어집니다.</p>

### 출력 

 <p>$Q$개의 줄에 걸쳐 각 $p$마다 맛 $t_i$가 $p$ 이상인 사과 중 크기 $s_i$가 가장 큰 사과의 개수를 한 줄에 하나씩 순서대로 출력합니다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>5</td><td class="subtask-body"><p>$t_1 = t_2 = \dots = t_N$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>15</td><td class="subtask-body"><p>$N \le 500$</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>30</td><td class="subtask-body"><p>$t_i \le 200\, 000$</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>50</td><td class="subtask-body"><p>추가 제약 조건이 없습니다.</p>
</td></tr></tbody></table></div>

