# [Silver I] 계산 로봇 - 22342 

[문제 링크](https://acmicpc.net/problem/22342) 

### 성능 요약

메모리: 17692 KB, 시간: 368 ms, 언어: C++20, 점수: 100점

### 분류

다이나믹 프로그래밍

### 제출 일자

2021년 08월 04일 11:42:08

### 문제 설명

<p>M개의 행(가로줄)과 N개의 열(세로줄)이 있는 격자의 각 칸에는 로봇이 있다.</p>

<p>각 행에는 위에서부터 아래로 1부터 M까지의 번호가 붙어 있고, 각 열에는 왼쪽에서부터 오른쪽으로 1 부터 N까지의 번호가 붙어 있다. 이를 통해 격자 칸의 위치를 (행 번호, 열 번호)의 좌표로 표시할 수 있다.</p>

<p>각 로봇은 하나 이상의 <strong>입력 값</strong>, 하나의 <strong>저장 값</strong>, 하나의 <strong>출력 값</strong>을 가진다.</p>

<p>로봇들은 제일 왼쪽 열의 로봇들부터 열 번호 순서대로 동작한다. 같은 열에 있는 로봇들은 동시에 동작 한다.</p>

<p>로봇들의 동작은 다음과 같다. (표현 |A|는 정수 A의 절댓값을 의미한다. 즉, A ≥ 0인 경우 |A| = A, A &lt; 0 인 경우 |A| = −A.)</p>

<ul>
<li>제일 왼쪽 열에 있는 로봇의 입력 값은 0 하나로 정한다</li>
<li>좌표 (i, j)의 로봇의 입력 값은 |i−a| ≤ j −b, b &lt; j인 모든 좌표 (a, b)에 있는 로봇들의 출력 값들이다. (아래 그림에서 별로 표시된 칸의 로봇의 입력 값들은 왼쪽 회색 칸들의 로봇들의 출력 값들이다.)</li>
</ul>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/86260f1f-3bf9-4fb1-9c31-4d9f876c3bb2/-/preview/" style="width: 205px; height: 171px;"></p>

<ul>
<li>각 로봇은 자신의 입력 값들 중 최댓값을 자신의 저장 값으로 한다.</li>
<li>각 로봇은 자신의 저장 값에 자신의 가중치 D<sub>i,j</sub>를 더한 값을 자신의 출력 값으로 한다.</li>
</ul>

<p>로봇들의 가중치를 입력받아 로봇들의 <strong>저장 값</strong> 중 <strong>최댓값</strong>(가장 큰 값)을 계산하는 프로그램을 작성하라.</p>

### 입력 

 <p>첫 번째 줄에 두 정수 M과 N이 공백 하나를 사이로 두고 주어진다.</p>

<p>다음 M개의 줄에는 로봇들의 가중치들이 행 순서대로 주어진다. 각각의 줄은 한 행에 해당하며 N개의 숫자(한 자리 수)로 이루어진 문자열이 주어진다. 각 숫자는 격자 칸의 로봇의 가중치를 의미한다. 즉, 여기서 i번째 줄의 j번째 문자가 D<sub>i,j</sub>이다.</p>

### 출력 

 <p>첫 번째 줄에 로봇들의 <strong>저장 값</strong> 중 최댓값을 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>3</td><td class="subtask-body"><p>N = 1.</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>8</td><td class="subtask-body"><p>N = 2.</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>9</td><td class="subtask-body"><p>M = 1.</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>21</td><td class="subtask-body"><p>M ≤ 100, N ≤ 100.</p>
</td></tr><tr data-subtask-id="5"><td>5</td><td>59</td><td class="subtask-body"><p>추가 제약 조건 없음.</p>
</td></tr></tbody></table></div>

