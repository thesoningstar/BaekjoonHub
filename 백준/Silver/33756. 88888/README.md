# [Silver III] 88888 - 33756 

[문제 링크](https://acmicpc.net/problem/33756) 

### 성능 요약

메모리: 111604 KB, 시간: 168 ms, 언어: PyPy3, 점수: 100점

### 분류

그리디, 수학

### 제출 일자

2025년 04월 03일 20:10:48

### 문제 설명

<p>중국에서는 $8$을 행운의 숫자로 여깁니다.</p>

<p>십진법으로 표현했을 때 모든 자릿수가 $8$인 수를 <strong>$8$-넘버</strong>라고 합시다. 예를 들어, $8$, $88$, $88\ 888\ 888$ 등이 $8$-넘버라고 할 수 있습니다.</p>

<p>어떤 양의 정수를 $8$개 이하의 $8$-넘버의 합으로 표현할 수 있다면, 이 정수를 <strong>행운의 수</strong>라고 합시다.</p>

<p>예를 들어, 정수 $64$는 $8+8+8+8+8+8+8+8$이므로 $8$개 이하의 $8$-넘버의 합으로 표현할 수 있습니다. 따라서 $64$는 행운의 수입니다.</p>

<p>하지만, 정수 $72$는 어떻게 해도 $8$개 이하의 $8$-넘버로 표현할 수 없습니다. 따라서 $72$는 행운의 수가 아닙니다.</p>

<p>양의 정수 $N$이 주어질 때, $N$이 행운의 수인지 판단하는 프로그램을 작성해 주세요.</p>

### 입력 

 <p>첫 번째 줄에 테스트 케이스의 개수 $T$가 주어집니다.</p>

<p>그다음 줄부터 $T$개의 테스트 케이스가 주어집니다. 각 테스트 케이스는 한 줄로 구성되며, 각각 양의 정수 $N$이 한 줄에 주어집니다.</p>

### 출력 

 <p>주어진 정수 $N$이 행운의 수라면 <code>Yes</code>를, 아니라면 <code>No</code>를 출력합니다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>19</td><td class="subtask-body"><p>$N &lt; 88$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>33</td><td class="subtask-body"><p>정답이 Yes인 경우, $N$은 $2$개 이하의 $8$-넘버로 표현할 수 있습니다.</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>48</td><td class="subtask-body"><p>추가 제약 조건이 없습니다.</p>
</td></tr></tbody></table></div>

