# [Gold IV] KSA 문자열 - 31433 

[문제 링크](https://acmicpc.net/problem/31433) 

### 성능 요약

메모리: 112732 KB, 시간: 148 ms, 언어: PyPy3, 점수: 100점

### 분류

그리디, 문자열

### 제출 일자

2024년 04월 17일 16:02:28

### 문제 설명

<p>KSAAC 운영진은 모두 KSA를 사랑하기 때문에 다음과 같은 조건을 만족하는 문자열을 좋아한다.</p>

<p>문자열의 길이를 $N$이라고 할 때, $1\leq i\leq N$인 모든 $i$에 대하여</p>

<ul>
<li>$i$를 $3$으로 나눈 나머지가 $1$이면 $i$번째 문자는 <span style="color:#e74c3c;"><code>K</code></span>이다.</li>
<li>$i$를 $3$으로 나눈 나머지가 $2$이면 $i$번째 문자는 <span style="color:#e74c3c;"><code>S</code></span>이다.</li>
<li>$i$를 $3$으로 나눈 나머지가 $0$이면 $i$번째 문자는 <span style="color:#e74c3c;"><code>A</code></span>이다.</li>
</ul>

<p>문자열에는 다음과 같은 시행을 $0$회 이상 수행할 수 있다.</p>

<ul>
<li>존재하는 아무 문자를 한 개 제거한다.</li>
<li>맨 앞에 아무 문자를 한 개 추가한다.</li>
<li>맨 뒤에 아무 문자를 한 개 추가한다.</li>
</ul>

<p>주어진 문자열 $X$에 적절한 시행을 하여 $X$를 $X$와 길이가 같으면서 KSAAC 운영진이 좋아하는 문자열로 바꾸려고 한다. 이때 필요한 시행의 최소 횟수를 구하여라.</p>

### 입력 

 <p>첫 번째 줄에 문자열 $X$가 주어진다.</p>

### 출력 

 <p>문자열 $X$를 $X$와 길이가 같으면서 KSAAC 운영진이 좋아하는 문자열로 바꾸기 위한 최소 시행 횟수를 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>10</td><td class="subtask-body"><p>$X$의 모든 문자가 동일</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>30</td><td class="subtask-body"><p>$|X| \geq 3$; $X$는 <span style="color:#e74c3c;"><code>KSA</code></span>로 시작</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>60</td><td class="subtask-body"><p>추가 제약 조건 없음</p>
</td></tr></tbody></table></div>

