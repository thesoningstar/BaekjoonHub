# [Silver III] 이번에는 C번이 문자열 - 29198 

[문제 링크](https://acmicpc.net/problem/29198) 

### 성능 요약

메모리: 119880 KB, 시간: 152 ms, 언어: PyPy3, 점수: 100점

### 분류

그리디, 정렬, 문자열

### 제출 일자

2024년 04월 19일 13:55:12

### 문제 설명

<p>지난 대회에 이어 이번에도 문자열 문제를 출제하고 싶은 에릭은 다음과 같은 문제를 떠올렸다. 정답 코드를 짜기 귀찮은 에릭을 위해 대신 문제를 풀어주자!</p>

<ul>
<li>길이가 $M$인 $N$개의 문자열 $S_1, S_2, \cdots, S_N$이 주어진다.</li>
<li>다음 방법으로 만들 수 있는 문자열 $T$ 중 <strong>사전순으로 가장 앞</strong>에 오는 것을 출력한다.
<ol>
<li>$S_1, S_2, \cdots, S_N$ 중 $K$개를 선택한 후, 이어 붙여서 길이 $K \cdot M$의 문자열을 만든다.</li>
<li>이렇게 얻은 $K \cdot M$개의 문자를 적당히 재배치하여 문자열 $T$를 만든다.</li>
</ol>
</li>
</ul>

<p>서로 다른 두 문자열 $a$, $b$에 대해 다음 중 하나가 성립할 때 문자열 $a$가 문자열 $b$보다 사전순으로 앞에 온다고 말한다.</p>

<ul>
<li>$a$가 $b$의 접두사</li>
<li>$a$와 $b$가 달라지는 첫 위치에서 $a$의 문자가 알파벳 순으로 $b$의 문자보다 앞에 위치함</li>
</ul>

### 입력 

 <p>첫 번째 줄에 세 정수 $N$, $M$, $K$가 공백으로 구분되어 주어진다.</p>

<p>$i + 1$번째 줄에는 문자열 $S_i$가 주어진다. $(1 \le i \le N)$</p>

### 출력 

 <p>$S_1, S_2, \cdots, S_N$을 이용하여 위에서 설명한 방법으로 만들 수 있는 문자열 $T$ 중 <strong>사전순으로 가장 앞</strong>에 오는 것을 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>15</td><td class="subtask-body"><p>$M = 1$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>20</td><td class="subtask-body"><p>$S_1 = S_2 = \cdots = S_N$</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>65</td><td class="subtask-body"><p>추가 제약 조건 없음</p>
</td></tr></tbody></table></div>

