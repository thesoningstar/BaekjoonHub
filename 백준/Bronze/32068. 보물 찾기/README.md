# [Bronze II] 보물 찾기 - 32068 

[문제 링크](https://acmicpc.net/problem/32068) 

### 성능 요약

메모리: 111256 KB, 시간: 424 ms, 언어: PyPy3, 점수: 100점

### 분류

구현, 수학

### 제출 일자

2024년 11월 30일 11:45:34

### 문제 설명

<p>당신은 친구인 다빈과 함께 아래와 같이 무한히 긴 수직선 위에서 보물찾기 놀이를 하고 있다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/4642f3fc-45a1-4528-bc2e-01104417793f/-/preview/" style="width: 446px; height: 41px;"></p>

<p>먼저 당신은 수직선에 있는 서로 다른 두 위치 $L$, $R$에 보물 두 개를 숨긴다. ($L &lt; R$) 아래는 숨긴 두 보물의 위치가 $L = -2$, $R = 3$인 경우의 예시이다. 주황색으로 표시된 두 개의 칸에 보물이 숨겨져 있다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/b43b2004-38a2-4a98-8d42-9022ce091c73/-/preview/" style="width: 446px; height: 42px;"></p>

<p>당신이 보물 두 개를 숨긴 다음, 다빈이 보물을 찾기 시작한다. 다빈은 당신이 정한 시작 위치 $S$에서 시작해, 아래 단계들을 순서대로 수행하며 보물을 찾을 것이다. 시작 위치 $S$는 항상 두 보물의 위치 $L$과 $R$ 사이에 있다. ($L &lt; S &lt; R$) 두 보물 중 하나의 보물을 찾으면 보물찾기 놀이가 끝난다.</p>

<ol>
<li>위치 $S$를 조사한다.</li>
<li>오른쪽으로 $1$칸 이동해, 위치 $S + 1$를 조사한다.</li>
<li>왼쪽으로 $2$칸 이동해, 위치 $S + 1 - 2$를 조사한다.</li>
<li>오른쪽으로 $3$칸 이동해, 위치 $S + 1 - 2 + 3$를 조사한다.</li>
<li>왼쪽으로 $4$칸 이동해, 위치 $S + 1 - 2 + 3 - 4$를 조사한다.</li>
<li>오른쪽으로 $5$칸 이동해, 위치 $S + 1 - 2 + 3 - 4 + 5$를 조사한다.</li>
<li>...</li>
</ol>

<p>즉, $x$번째 단계에서는, $x$가 짝수라면 오른쪽으로 $x-1$칸 이동하고 $x$가 홀수라면 왼쪽으로 $x-1$칸 이동해서 도착한 위치를 조사한다. 만약, 어떤 단계에서 조사한 칸에 보물이 있으면 보물찾기 놀이가 끝난다. 아래 그림은 $L = -2$, $R = 3$이고 다빈의 시작 위치 $S = 0$인 경우의 보물찾기 놀이의 과정이다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/3a54f084-201a-4299-bad7-fcf0a63eb0d8/-/preview/" style="width: 512px; height: 288px;"></p>

<p>5번째 단계에서 조사한 위치 $-2$에 보물이 있으므로, 5번째 단계에서 보물찾기 놀이가 끝난다.</p>

<p>당신이 정하는 세 변수 $L$, $R$, $S$의 값에 따라서, 보물찾기 놀이가 끝나는 단계가 달라진다. 따라서, 당신은 세 변수 값의 조합을 여러 가지 시도해 보려 한다.</p>

<p>각 경우에 대해, 두 보물의 위치 $L$, $R$과 다빈이 시작하는 위치 $S$가 주어졌을 때, 몇 번째 단계에서 보물찾기 놀이가 끝나는지 구하여라.</p>

### 입력 

 <p>첫 번째 줄에 당신이 시도해 볼 경우의 수 $T$가 주어진다. 이후 $T$개의 줄에, 각 경우에 대해 세 변수 $L$, $R$, $S$의 값이 공백으로 구분되어 주어진다.</p>

### 출력 

 <p>$T$개의 줄에 걸쳐, 각 경우에 몇 번째 단계에서 보물찾기 놀이가 끝나는지 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>8</td><td class="subtask-body"><p>$T = 1$, $R = 1$, $S = 0$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>9</td><td class="subtask-body"><p>$T = 1$, $L = -1$, $S = 0$</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>15</td><td class="subtask-body"><p>$-1\,000 \le L \le -1$, $1 \le R \le 1\,000$, $S = 0$</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>16</td><td class="subtask-body"><p>$-1\,000 \le L &lt; S &lt; R \le 1\,000$</p>
</td></tr><tr data-subtask-id="5"><td>5</td><td>52</td><td class="subtask-body"><p>추가 제약 조건 없음.</p>
</td></tr></tbody></table></div>

