# [Silver V] 문자열 회전 - 35429 

[문제 링크](https://acmicpc.net/problem/35429) 

### 성능 요약

메모리: 159112 KB, 시간: 156 ms, 언어: PyPy3, 점수: 100점

### 분류

애드 혹, 문자열

### 제출 일자

2026년 04월 08일 17:06:20

### 문제 설명

<p><a href="https://acmicpc.net/problem/1845"><em>배열 회전</em></a>을 성공적으로 끝낸 승원이는 이제 <strong>문자열 회전</strong>을 하려고 한다. 알파벳 대문자로만 이루어진 길이 $N$의 문자열 $S$가 주어질 때, <strong>문자열 회전</strong>을 최대 $N$번 시행해 $S$에 존재하는 부분 문자열 <span style="color:#e74c3c;"><code>GSHS</code></span>의 개수를 최대로 만들려고 한다.</p>

<p><strong>문자열 회전</strong>이란 다음과 같다:</p>

<ul>
<li>$1 \le l \le r \le N$을 만족하는 정수 $l$과 $r$을 고른다.</li>
<li>그 뒤, $S$의 $i$번째 문자를 $a_i$라 할 때, $a_l, a_{l+1}, a_{l+2}, \cdots, a_{r-1}, a_r$을 $a_r, a_{r-1}, a_{r-2}, \cdots, a_{l+1}, a_l$로 바꾼다.</li>
</ul>

<p>부분 문자열의 정의는 아래 노트를 참고하라.</p>

### 입력 

 <p>첫 번째 줄에 문자열의 길이 $N$이 주어진다.</p>

<p>두 번째 줄에 알파벳 대문자로만 이루어진 문자열 $S$가 주어진다.</p>

### 출력 

 <p>첫 번째 줄에 만들 수 있는 부분 문자열 <span style="color:#e74c3c;"><code>GSHS</code></span>의 최대 개수를 출력하라.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>4</td><td class="subtask-body"><p>문자열은 <span style="color:#e74c3c;"><code>S</code></span>, <span style="color:#e74c3c;"><code>H</code></span>로만 이루어져 있음</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>10</td><td class="subtask-body"><p>$N \le 4$</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>27</td><td class="subtask-body"><p>$N \le 1 \, 000$</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>59</td><td class="subtask-body"><p>추가 제약 조건 없음</p>
</td></tr></tbody></table></div>

