# [Silver I] 거울 - 34201 

[문제 링크](https://acmicpc.net/problem/34201) 

### 성능 요약

메모리: 146260 KB, 시간: 152 ms, 언어: PyPy3, 점수: 100점

### 분류

애드 혹, 그리디, 수학

### 제출 일자

2026년 01월 31일 11:45:02

### 문제 설명

<p>당신은 수직선 위에서 게임을 하고 있다. 당신의 캐릭터는 위치 $s$에 있으며, 수직선 위에는 $N$개의 거울이 배치되어 있다. 각 거울의 위치는 왼쪽부터 $A_1 ≤ A_2 ≤ \cdots ≤ A_N$으로 나타낼 수 있다. 한 위치에 여러 개의 거울이 있을 수도 있다.</p>

<p>당신은 거울을 사용해 캐릭터의 위치를 바꿀 수 있다. 이때, 거울을 사용하면 캐릭터의 위치는 거울을 기준으로 점대칭인 지점으로 이동한다. 즉, 당신의 캐릭터가 위치 $a$에 있을 때 위치 $b$에 있는 거울을 사용하면 당신의 캐릭터는 위치 $2b − a$로 이동한다.</p>

<p>$N$개의 거울은 정확히 한 번씩 사용되어야 한다. 즉, 한 거울을 사용하지 않고 무시할 수는 없으며, 한 거울을 두 번 이상 사용할 수도 없다. 각 거울을 모두 정확히 한 번씩 사용해야 하는 것을 제외하고는, 거울은 당신이 원하는 아무 순서대로 사용할 수 있다.</p>

<p>당신은 이 조건하에서 캐릭터의 위치의 최댓값을 계산하여 출력해야 한다.</p>

### 입력 

 <p>첫째 줄에는 거울의 수 $N$과 당신의 위치 $s$가 공백으로 구분되어 주어진다.</p>

<p>둘째 줄에는 각 거울의 위치 $A_1 , A_2 ,\cdots , A_N$이 공백으로 구분되어 주어진다.</p>

### 출력 

 <p>$N$개의 거울을 모두 정확히 한 번씩 사용했을 때 캐릭터의 최종 위치의 최댓값을 출력한다.</p>

<p>답이 커질 수 있으므로 일부 프로그래밍 언어에서는 64비트 정수 변수(<code>long long</code>)를 사용해야 할 수도 있음에 유의하라.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>7</td><td class="subtask-body"><p>$N ≤ 2$.</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>25</td><td class="subtask-body"><p>$N$은 짝수, $A_1 = A_2 = \cdots = A_{N/2} &lt; s &lt; A_{N/2+1} = A_{N/2+2} = \cdots = A_{N}$.</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>19</td><td class="subtask-body"><p>$N$은 짝수, $A_{N/2} &lt; s &lt; A_{N/2+1}$.</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>49</td><td class="subtask-body"><p>추가 제약 조건 없음.</p>
</td></tr></tbody></table></div>

