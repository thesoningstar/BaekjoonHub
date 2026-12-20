# [Silver IV] 불꽃놀이 - 21557 

[문제 링크](https://acmicpc.net/problem/21557) 

### 성능 요약

메모리: 143476 KB, 시간: 184 ms, 언어: PyPy3, 점수: 100점

### 분류

그리디

### 제출 일자

2024년 04월 26일 18:27:10

### 문제 설명

<p>폴리매스 왕국의 사람들은 불의 돌을 이용해 불꽃놀이를 합니다. 오늘의 불꽃놀이는 $N$개의 폭죽 더미를 이용할 예정입니다.</p>

<p>당신은 아래 작업을 정확히 $N-2$번 반복해서 폭죽을 터뜨리려고 합니다.</p>

<ul>
<li>양 끝 폭죽 더미를 제외한 폭죽 더미를 하나 고릅니다.</li>
<li>해당 폭죽 더미의 폭죽을 모두 터뜨립니다.</li>
<li>폭발한 폭죽 더미는 사라지고, 양 옆으로 가장 가까운 폭죽 더미의 높이가 1씩 감소합니다.</li>
</ul>

<p>불꽃놀이가 끝나고 나면 두 개의 폭죽 더미만이 남습니다. 한 번 불꽃놀이에 사용한 폭죽 더미는 재사용이 불가능하기 때문에, 남은 두 폭죽 더미의 높이 중 더 큰 값을 최소화하려고 합니다. 이 값을 찾는 프로그램을 작성해 봅시다.</p>

### 입력 

 <p>첫 줄에는 폭죽 더미의 개수 $N$이 주어집니다. 다음 줄에는 각 폭죽 더미의 높이 $A_1, A_2, \cdots, A_N$이 주어어집니다.</p>

### 출력 

 <p>마지막 두 폭죽 더미 중 더 높은 것의 높이의 최솟값을 출력합니다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>10</td><td class="subtask-body"><p>$N \le 9$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>31</td><td class="subtask-body"><p>$A_1 &lt; A_2 &lt; \cdots &lt; A_N$</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>59</td><td class="subtask-body"><p>추가 제한 조건이 없습니다.</p>
</td></tr></tbody></table></div>

