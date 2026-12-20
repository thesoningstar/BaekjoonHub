# [Silver III] 피하자 - 25379 

[문제 링크](https://acmicpc.net/problem/25379) 

### 성능 요약

메모리: 264384 KB, 시간: 520 ms, 언어: PyPy3, 점수: 100점

### 분류

그리디

### 제출 일자

2023년 03월 05일 13:42:54

### 문제 설명

<p>음이 아닌 정수로 이루어진 길이 N의 배열 A = [A<sub>1</sub>, A<sub>2</sub>, · · · , A<sub>N</sub>]가 있다. 배열 A에서 인접한 두 수를 교환하는 시행을 원하는 만큼 할 수 있다. 이 때, 홀수와 짝수가 인접한 경우가 최대 1번 등장하도록 하는 시행의 최소 횟수를 구하여라. 단, 0 또한 짝수로 간주함에 유의하라.</p>

<p>예를 들어, 아래 그림과 같이 A = [4, 5, 1, 0]인 상황을 살펴보자. 이 경우, 마지막 두 원소를 교환하는 시행 과 가운데 두 원소를 교환하는 시행을 차례로 수행하면 A가 [4, 0, 5, 1]이 되어 홀수와 짝수가 인접한 경우가 최대 1번 등장하도록 할 수 있다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/f67afa9a-1465-4db3-8bb4-29e6d107cec5/-/preview/" style="width: 203px; height: 250px;"></p>

### 입력 

 <p>첫 번째 줄에 정수 N이 주어진다.</p>

<p>두 번째 줄에 배열의 원소 A<sub>1</sub>, A<sub>2</sub>, · · · , A<sub>N</sub>이 사이에 공백을 두고 주어진다.</p>

### 출력 

 <p>첫 번째 줄에 답을 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>10</td><td class="subtask-body"><p>N ≤ 3.</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>40</td><td class="subtask-body"><p>N ≤ 1 000.</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>50</td><td class="subtask-body"><p>추가 제약 조건 없음.</p>
</td></tr></tbody></table></div>

