# [Silver IV] 격자 막기 - 33754 

[문제 링크](https://acmicpc.net/problem/33754) 

### 성능 요약

메모리: 133576 KB, 시간: 128 ms, 언어: PyPy3, 점수: 100점

### 분류

애드 혹, 구현

### 제출 일자

2025년 04월 03일 19:52:45

### 문제 설명

<p>여러분에게 $2\times N$ 격자가 주어집니다. 이때 이 격자에서 $i$행 $j$열의 칸을 $(i, j)$로 표시합니다. 격자의 각 칸에는 $0$ 또는 $1$의 숫자가 적혀 있습니다.</p>

<p>이때, $(1,1)$에서 상하좌우로 인접한 칸으로 이동하는 것만을 반복하여 $(2,N)$으로 이동하는 방법 중 $1$이 적힌 칸만 지나가는 방법이 없는 경우, 격자가 <strong>막혀 있다</strong>고 합니다.</p>

<p>여러분은 다음 연산을 가능한 한 적은 횟수로 사용하여 격자를 막혀 있는 상태로 만들어야 합니다.</p>

<ul>
<li>$(1, 1)$과 $(2, N)$을 제외한 칸들 중 $1$이 적힌 한 칸을 골라 $1$을 지우고 $0$을 새로 적습니다.</li>
</ul>

<p>격자를 막혀 있는 상태로 만들기 위해 필요한 연산의 최소 횟수를 구하는 프로그램을 작성해 주세요.</p>

### 입력 

 <p>첫 번째 줄에 정수 $N$이 주어집니다.</p>

<p>두 번째 줄에는 격자의 첫 번째 행에 적힌 $N$개의 정수가 공백으로 구분되어 주어집니다. 다시 말해, 그중 $k$번째 정수는 $(1,k)$에 적힌 정수와 같습니다.</p>

<p>세 번째 줄에는 격자의 두 번째 행에 적힌 $N$개의 정수가 공백으로 구분되어 주어집니다. 다시 말해, 그중 $k$번째 정수는 $(2,k)$에 적힌 정수와 같습니다.</p>

### 출력 

 <p>한 줄에 격자를 막혀 있는 상태로 만들기 위해 필요한 연산의 최소 횟수를 출력하세요.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>5</td><td class="subtask-body"><p>$N = 3$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>12</td><td class="subtask-body"><p>모든 $1 \le k \le N$에 대하여, $(1,k)$와 $(2,k)$에는 같은 정수가 적혀 있습니다.</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>62</td><td class="subtask-body"><p>주어진 격자는 막혀 있는 상태가 아닙니다.</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>21</td><td class="subtask-body"><p>추가 제약 조건이 없습니다.</p>
</td></tr></tbody></table></div>

