# [Gold V] 물류 작업 최적화 - 33755 

[문제 링크](https://acmicpc.net/problem/33755) 

### 성능 요약

메모리: 171168 KB, 시간: 220 ms, 언어: PyPy3, 점수: 100점

### 분류

다이나믹 프로그래밍, 최대 부분 배열 문제, 누적 합

### 제출 일자

2025년 04월 03일 19:55:52

### 문제 설명

<p>진흥이가 운영하는 물류 창고에서는 시각 $1$부터 $N$까지의 시간 동안 물류가 들어오거나 나갑니다. 특정 시각 $i$에서 <strong>순수 물류량</strong>은 들어온 물류량에서 나간 물류량을 뺀 값으로 정의되며, $A_i$로 표현됩니다. 이때 $A_i$의 절댓값은 $1000$ 이하입니다.</p>

<p>창고에서는 특정 시각에 업무를 처리하기 위해 아르바이트를 고용하려고 합니다. 아르바이트생이 일하는 동안 최대한 많은 물류를 처리할 수 있도록, 해당 시각 $t$을 포함하는 연속된 시간 구간 $[l,r]$을 적절히 선택하여 그 구간 내에서 처리하는 총 물류량 $A_{l} + A_{l+1} + \dots + A_{r}$을 최대로 만들려고 합니다. 이때, 선택된 구간에서 총 물류량이 음수일 수도 있음에 유의하세요.</p>

<p>아르바이트를 효율적으로 고용하기 위해, 각 시각 $t = 1, 2, \dots, N$에 대해, 그 시각을 포함하는 구간 중 총 물류량이 최대가 되는 값을 구하는 프로그램을 작성하세요.</p>

### 입력 

 <p>첫 번째 줄에 총 시간을 나타내는 정수 $N$이 주어집니다.</p>

<p>두 번째 줄에 각 시각에 해당되는 순수 물류량을 의미하는 정수 $A_{1}, A_{2}, \dots, A_{N}$이 공백으로 구분되어 주어집니다.</p>

### 출력 

 <p>시각 $t = 1, 2, \dots , N$에 대해 각각, 해당 시각을 포함하는 구간 중 총 물류량이 최대가 되는 값을 공백으로 구분하여 출력하세요.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>11</td><td class="subtask-body"><p>모든 $i$에 대해, $A_{i} \ge 0$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>12</td><td class="subtask-body"><p>$N \le 50$</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>13</td><td class="subtask-body"><p>$N \le 500$</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>14</td><td class="subtask-body"><p>$N \le 5000$</p>
</td></tr><tr data-subtask-id="5"><td>5</td><td>15</td><td class="subtask-body"><p>$A_{i} \lt 0$인 $i$는 $5$개 이하</p>
</td></tr><tr data-subtask-id="6"><td>6</td><td>35</td><td class="subtask-body"><p>추가 제약 조건이 없습니다.</p>
</td></tr></tbody></table></div>

