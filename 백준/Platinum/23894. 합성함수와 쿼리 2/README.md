# [Platinum III] 합성함수와 쿼리 2 - 23894 

[문제 링크](https://acmicpc.net/problem/23894) 

### 성능 요약

메모리: 479528 KB, 시간: 1416 ms, 언어: PyPy3, 점수: 100점

### 분류

자료 구조, 함수형 그래프, 그래프, 그래프 탐색, 희소 배열

### 제출 일자

2022년 12월 22일 21:43:34

### 문제 설명

<p>함수 $f : \{1, 2, \cdots, N\} → \{1, 2, \cdots,&nbsp;N\}$의 각각의 함숫값 $f(1), f(2), \cdots, f(N)$이 주어진다. 이 때, 다음 쿼리를 수행하는 프로그램을 작성하시오.</p>

<ul>
<li><code>1 x</code> : $f(1)$의 값을 $x$로 변경한다.</li>
<li><code>2 m x</code> : $f^m (x)$의 값을 출력한다.</li>
</ul>

<p>여기서 $f^m$은 $f$를 $m$번 합성한 함수로, $f^1 (x)&nbsp;= f(x)$이고 $m \ge&nbsp;2$인 모든 자연수 $m$에 대해 $f^m (x) = (f \circ f^{m-1})(x) = f( f^{m-1} (x) ) $를 만족한다.</p>

### 입력 

 <p>첫째 줄에 자연수 $N$이 주어진다.</p>

<p>둘째 줄에는&nbsp;초기 상태의 $f(1), f(2), \cdots, f(N)$이 차례대로 주어진다.</p>

<p>셋째 줄에는&nbsp;쿼리의 개수 $Q$가 주어진다.</p>

<p>넷째 줄부터 $Q$개의 줄에는 쿼리가 한 줄에 하나씩 주어진다.</p>

### 출력 

 <p>2번 쿼리의 결과를 한 줄에 하나씩 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>6</td><td class="subtask-body"><p>모든 2번 쿼리의 $m \le&nbsp;100$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>13</td><td class="subtask-body"><p>$1 \le&nbsp;N \cdot Q \le&nbsp;1,000,000 $</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>19</td><td class="subtask-body"><p>$ 1 \le N \le 1,000&nbsp;$</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>62</td><td class="subtask-body"><p>추가적인 제한이 없다.</p>
</td></tr></tbody></table></div>

