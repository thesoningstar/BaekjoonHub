# [Platinum V] 조약돌 - 25378 

[문제 링크](https://acmicpc.net/problem/25378) 

### 성능 요약

메모리: 110724 KB, 시간: 128 ms, 언어: PyPy3, 점수: 100점

### 분류

다이나믹 프로그래밍

### 제출 일자

2024년 07월 05일 14:15:02

### 문제 설명

<p>좌우 한 줄로 있는 N개의 장소 각각에 조약돌이 몇 개씩 놓여 있다.</p>

<p>철수가 할 수 있는 작업의 종류는 아래 두 가지이다.</p>

<ol>
<li>인접한 두 장소에서 <strong>임의의 동일한 개수</strong>의 조약돌을 가져가기</li>
<li>한 장소에서 <strong>임의의 개수</strong>의 조약돌을 가져가기</li>
</ol>

<p>어떤 장소에 조약돌이 더 이상 없는 경우에도 그 장소는 그대로 남아 있어서, 초기에 인접하지 않았던 두 장소가 인접한 것으로 바뀌지 않는다.</p>

<p>철수는 위의 두 작업 중 하나를 골라서 실행하는 것을 반복하여 모든 조약돌을 가져가려고 한다.</p>

<p>초기에 각 장소에 있는 조약돌들의 개수를 입력받아, 철수가 할 수 있는 최소의 작업 횟수를 계산하는 프로그램을 작성하라.</p>

### 입력 

 <p>첫 번째 줄에 장소의 개수 N이 주어진다.</p>

<p>두 번째 줄에 N개의 장소 각각에 있는 조약돌 개수가 왼쪽 장소에 해당하는 것부터 순서대로 공백 하나씩을 사이로 두고 주어진다.</p>

### 출력 

 <p>첫 번째 줄에 답을 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>6</td><td class="subtask-body"><p>N = 3.</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>11</td><td class="subtask-body"><p>N ≤ 15.</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>19</td><td class="subtask-body"><p>N ≤ 300.</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>27</td><td class="subtask-body"><p>각 장소의 초기 조약돌 개수가 2 500 이하이다.</p>
</td></tr><tr data-subtask-id="5"><td>5</td><td>37</td><td class="subtask-body"><p>추가 제약 조건 없음.</p>
</td></tr></tbody></table></div>

