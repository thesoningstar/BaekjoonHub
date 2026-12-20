# [Gold I] 원형 불꽃놀이 - 21563 

[문제 링크](https://acmicpc.net/problem/21563) 

### 성능 요약

메모리: 145144 KB, 시간: 176 ms, 언어: PyPy3, 점수: 100점

### 분류

애드 혹, 그리디

### 제출 일자

2024년 04월 19일 15:45:26

### 문제 설명

<p>폴리매스 문명의 사람들은 불의 돌을 이용해 불꽃놀이를 한 것으로 알려져 있습니다. 불꽃놀이는 <strong>원형으로 놓여진</strong> $N$개의 폭죽 더미를 이용한 것으로 추정됩니다.</p>

<p>불꽃놀이는 아래 작업을 정확히 $N-2$번 반복해서 이루어졌습니다.</p>

<ul>
<li>폭죽 더미를 하나 고릅니다.</li>
<li>해당 폭죽 더미의 폭죽을 모두 터뜨립니다.</li>
<li>폭발한 폭죽 더미는 사라지고, 양 옆으로 가장 가까운 폭죽 더미의 높이가 1씩 감소합니다.</li>
</ul>

<p>불꽃놀이가 끝나고 나면 두 개의 폭죽 더미만이 남습니다. 한 번 불꽃놀이에 사용한 폭죽 더미는 재사용이 불가능하기 때문에, 사람들은 남은 두 폭죽 더미의 높이 중 <strong>더 큰 값을 최소화</strong>하려고 했습니다. 이 값을 찾는 프로그램을 작성해 봅시다.</p>

### 입력 

 <p>첫 줄에는 폭죽 더미의 개수 $N$이 주어집니다.</p>

<p>다음 줄에는 각 폭죽 더미의 높이 $A_1, A_2, \cdots, A_N$이 시계 방향으로 순서대로 주어집니다.</p>

### 출력 

 <p>마지막 두 폭죽 더미 중 더 높은 것의 높이의 최솟값을 출력합니다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>35</td><td class="subtask-body"><p>$N \le 1000$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>65</td><td class="subtask-body"><p>추가 제한 조건이 없습니다.</p>
</td></tr></tbody></table></div>

