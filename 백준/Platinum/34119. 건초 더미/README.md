# [Platinum II] 건초 더미 - 34119 

[문제 링크](https://acmicpc.net/problem/34119) 

### 성능 요약

메모리: 59460 KB, 시간: 1068 ms, 언어: C++17, 점수: 150점

### 분류

이분 탐색, 자료 구조, 그리디, 오프라인 쿼리, 세그먼트 트리

### 제출 일자

2025년 08월 28일 22:47:02

### 문제 설명

<p>수직선의 위치 $0$에서 오른쪽 방향으로 정수 크기의 힘을 가진 화살이 발사된다. 각 정수 위치 $i$ ($1 ≤ i ≤ N$)에는 방어력 $D_i$를 가진 건초 더미를 최대 하나 설치할 수 있다.</p>

<p>화살이 건초 더미에 부딪쳤을 때 화살의 힘이 방어력보다 작거나 같으면, 화살은 즉시 멈춘다. 반대로 화살의 힘이 방어력보다 크면, 힘이 방어력 $D_i$ 만큼 감소한 뒤 건초 더미를 관통해 계속 날아간다.</p>

<p>두 정수 $X$, $P$에 대하여 $f(X, P)$의 값을 "<strong>힘이 $P$인 화살이 위치 $X$에서 멈추거나 위치 $X$보다 왼쪽에서 멈추도록 하기 위해 설치해야 하는 건초 더미의 최소 개수</strong>" 라고 정의하자. 만약 어떠한 설치 방법으로도 화살을 멈추게 할 수 있는 방법이 없다면, <strong>$</strong>f(X, P) = −1<strong>$</strong>로 정의한다.</p>

<p>$Q$개의 정수 쌍 $(X_j , P_j )$ ($1 ≤ j ≤ Q$)에 대해 각각 $f(X , P )$의 값을 구하는 프로그램을 작성하라.</p>

### 입력 

 <p>첫 번째 줄에는 건초 더미의 설치할 수 있는 위치의 개수 $N$과 발사되는 화살의 횟수 $Q$가 공백을 사이에 두고 주어진다.</p>

<p>두 번째 줄에는 위치 $i$ ($1 ≤ i ≤ N$)에 놓을 수 있는 건초 더미의 방어력 $D_1 , D_2 , \cdots, D_N$이 공백을 사이에 두고 주어진다.</p>

<p>세 번째 줄부터 $Q$개의 줄에 걸쳐 $Q$개의 정수 쌍이 주어진다. 이 중 $j$ ($1 ≤ j ≤ Q$)번째 줄에는 $X_j$와 $P_j$가 공백을 사이에 두고 주어진다.</p>

### 출력 

 <p>$Q$개의 줄을 출력한다. 이 중 $j$ ($1 ≤ j ≤ Q$)번째 줄에는 $f(X_j , P_j )$의 값을 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>6</td><td class="subtask-body"><p>$N, Q ≤ 18$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>16</td><td class="subtask-body"><p>$N, Q ≤ 5\, 000$</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>18</td><td class="subtask-body"><p>$1 ≤ i ≤ N$인 모든 $i$에 대하여 $D_i ≤ 300$</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>32</td><td class="subtask-body"><p>$1 ≤ i &lt; N$인 모든 $i$에 대하여 $D_i ≤ D_{i+1}$</p>
</td></tr><tr data-subtask-id="5"><td>5</td><td>28</td><td class="subtask-body"><p>$N = Q$, $1 ≤ j ≤ Q$인 모든 $j$에 대하여 $X_j = j$, $P_1 = P_2 = \cdots = P_Q$</p>
</td></tr><tr data-subtask-id="6"><td>6</td><td>16</td><td class="subtask-body"><p>$1 ≤ j ≤ Q$인 모든 $j$에 대하여 $X_j = N$</p>
</td></tr><tr data-subtask-id="7"><td>7</td><td>12</td><td class="subtask-body"><p>$1 ≤ i &lt; j ≤ N$인 모든 $i$, $j$에 대하여 $D_i ≠ D_j$</p>
</td></tr><tr data-subtask-id="8"><td>8</td><td>22</td><td class="subtask-body"><p>추가 제약 사항 없음.</p>
</td></tr></tbody></table></div>

