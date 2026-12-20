# [Silver I] 직각이등변삼각형 - 34116 

[문제 링크](https://acmicpc.net/problem/34116) 

### 성능 요약

메모리: 120972 KB, 시간: 228 ms, 언어: PyPy3, 점수: 100점

### 분류

애드 혹, 기하학, 수학

### 제출 일자

2025년 08월 17일 09:49:12

### 문제 설명

<p>$2$차원 평면 위에 서로 다른 $N$개의 점이 있다. $1 ≤ i ≤ N$인 각 $i$에 대해, $i$번째 점의 좌표는 $(x_i , y_i )$이다.</p>

<p><strong>이등변삼각형</strong>이란, 세 변 중 길이가 같은 두 변이 있는 삼각형을 의미한다. <strong>직각삼각형</strong>이란, 한 내각이 직각($90^\circ$) 인 삼각형을 의미한다. 직각삼각형의 <strong>빗변</strong>이란, 직각삼각형에서 직각과 마주보는 변을 의미하며, 길이가 가장 긴 변이기도 하다.</p>

<p><strong>직각이등변삼각형</strong>이란, 직각삼각형이면서 이등변삼각형인 삼각형을 의미한다. 즉, 삼각형의 한 내각이 직각이고, 빗변이 아닌 두 변의 길이가 서로 같은 삼각형을 의미한다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/bbae1cac-86f9-4de0-9a82-f6a076846219/-/preview/" style="width: 400px; height: 149px;"></p>

<p>다음 두 조건을 모두 만족하는 직각이등변삼각형 중 빗변의 길이가 가장 짧은 것의 빗변의 길이를 구하는 프로그램을 작성하라.</p>

<ul>
<li>$N$개의 점 $(x_1 , y_1 ),(x_2 , y_2 ), \cdots ,(x_N , y_N )$은 모두 직각이등변삼각형의 경계(변 위)나 내부에 위치한다. 어떤 점이 직각이등변삼각형의 꼭짓점에 위치하는 경우도 경계에 위치한 것으로 간주한다.</li>
<li>빗변이 $x$축과 평행하다. 즉, 직각이등변삼각형의 빗변의 두 끝점의 $y$좌표가 같다. 이는 다음 그림과 같이 직각이 빗변의 위쪽에 있는 직각이등변삼각형과 직각이 빗변의 아래쪽에 있는 두 종류의 직각이등변삼각형만 조건을 만족함을 의미한다.</li>
</ul>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/15ec16aa-ef48-4a04-8ae7-8bf85e492838/-/preview/" style="width: 382px; height: 115px;"></p>

<p>예를 들어, 다음 그림과 같이 $5$개의 점 $(0, −1), (2, 4), (4, −1), (−1, 2), (3, 1)$이 주어졌다고 하자. 점은 크기를 갖지 않으나, 그림에서는 편의를 위해 점을 원으로 표현하였다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/844e78b7-1c24-40b7-94e6-8a6c847f8cf1/-/preview/" style="width: 241px; height: 242px;"></p>

<p>직각이 빗변의 위쪽에 있는 직각이등변삼각형 중 빗변의 길이가 가장 짧은 것은 아래 그림과 같이 세 꼭짓점이 $(1.5, 4.5),(−4, −1),(7, −1)$인 삼각형이며, 이 직각이등변삼각형의 빗변의 길이는 $11$이다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/57133d79-3668-4847-b426-241dcc137bfa/-/preview/" style="width: 452px; height: 275px;"></p>

<p>직각이 빗변의 아래쪽에 있는 직각이등변삼각형 중 빗변의 길이가 가장 짧은 것은 아래 그림과 같이 세 꼭짓점이 $(2, −3),(−5, 4),(9, 4)$인 삼각형이며, 이 직각이등변삼각형의 빗변의 길이는 $14$이다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/57d38af8-bb45-42dc-919f-bfaed5935a5c/-/preview/" style="width: 555px; height: 310px;"></p>

<p>두 직각이등변삼각형 중 빗변의 길이가 짧은 것은 직각이 빗변의 위쪽에 있는 경우이므로 $11$이 구하고자 하는 길이가 된다.</p>

### 입력 

 <p>첫 번째 줄에 정수 $N$이 주어진다.</p>

<p>다음 $N$개의 줄 중 $i$ ($1 ≤ i ≤ N$)번째 줄에는 두 정수 $x_i$ 와 $y_i$가 공백을 사이에 두고 주어진다.</p>

### 출력 

 <p>첫 번째 줄에 조건을 모두 만족하는 직각이등변삼각형 중 빗변의 길이가 가장 짧은 것의 빗변의 길이를 출력한다. 답이 항상 정수임을 증명할 수 있다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>10</td><td class="subtask-body"><p>$N ≤ 2$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>18</td><td class="subtask-body"><p>$N ≤ 3$</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>20</td><td class="subtask-body"><p>$N ≤ 50$이고, $1 ≤ i ≤ N$인 각 $i$에 대해 $−30 ≤ x_i , y_i ≤ 30$이다.</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>10</td><td class="subtask-body"><p>$N ≤ 50$</p>
</td></tr><tr data-subtask-id="5"><td>5</td><td>4</td><td class="subtask-body"><p>$2 ≤ i ≤ N$인 각 $i$에 대해 $y_i = y_{i-1}$이다. 즉, 모든 점의 $y$좌표가 서로 같다.</p>
</td></tr><tr data-subtask-id="6"><td>6</td><td>6</td><td class="subtask-body"><p>$1 ≤ i ≤ N$인 각 $i$에 대해 $x_i = y_i$이다.</p>
</td></tr><tr data-subtask-id="7"><td>7</td><td>10</td><td class="subtask-body"><p>주어진 조건을 모두 만족하면서 빗변의 길이가 가장 짧은 직각이등변삼각형 중 적어도 하나는 빗변의 중점이 $(0, 0)$이다.</p>
</td></tr><tr data-subtask-id="8"><td>8</td><td>22</td><td class="subtask-body"><p>추가 제약 조건 없음.</p>
</td></tr></tbody></table></div>

