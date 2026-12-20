# [Bronze III] 피드백 - 18856 

[문제 링크](https://acmicpc.net/problem/18856) 

### 성능 요약

메모리: 109240 KB, 시간: 112 ms, 언어: PyPy3

### 분류

구현

### 제출 일자

2024년 04월 26일 16:33:00

### 문제 설명

<p>N이 주어졌을 때, 아래 조건을 만족하는 수열 A를 구해보자.</p>

<ul>
<li>A의 크기는 N이다.</li>
<li>1 ≤ i ≤ N-1에 대해서, A<sub>i</sub> &lt; A<sub>i+1</sub>을 만족해야 한다.</li>
<li>1 ≤ A<sub>i</sub> ≤ 1,000을 만족해야 한다.</li>
<li>A<sub>2</sub>는 2가 되어야 한다.</li>
<li>A<sub>N</sub>은 소수가 되어야 한다.</li>
</ul>

### 입력 

 <p>첫째 줄에 N이 주어진다.</p>

### 출력 

 <p>첫째 줄에 N을 출력한다.</p>

<p>둘째 줄에 A<sub>1</sub>, A<sub>2</sub>, ..., A<sub>N</sub>을 공백으로 구분해서 출력한다.</p>

### 채점

<ul>
<li><span class="result-wa">틀렸습니다 [1]</span>: 출력한 N이 입력으로 주어진 N과 다름</li>
<li><span class="result-wa">틀렸습니다 [2]</span>: A<sub>2</sub> = 2가 아님</li>
<li><span class="result-wa">틀렸습니다 [3]</span>:&nbsp;1 ≤ i ≤ N-1에 대해서, A<sub>i</sub> &lt; A<sub>i+1</sub>을 만족하지 않음</li>
</ul>

