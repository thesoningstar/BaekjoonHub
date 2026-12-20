# [Platinum I] Cow Sorting - 6223 

[문제 링크](https://acmicpc.net/problem/6223) 

### 성능 요약

메모리: 123760 KB, 시간: 184 ms, 언어: PyPy3

### 분류

순열 사이클 분할, 그리디

### 제출 일자

2023년 09월 19일 15:58:40

### 문제 설명

<p>Farmer John's N (1 &lt;= N &lt;= 10,000) cows are lined up to be milked in the evening. Each cow has a unique "grumpiness" level in the range 1...100,000. Since grumpy cows are more likely to damage FJ's milking equipment, FJ would like to reorder the cows in line so they are lined up in increasing order of grumpiness. During this process, the places of any two cows (not necessarily adjacent) can be interchanged. Since grumpy cows are harder to move, it takes FJ a total of X+Y units of time to exchange two cows whose grumpiness levels are X and Y.</p>

<p>Please help FJ calculate the minimal time required to reorder the cows.</p>

### 입력 

 <ul>
<li>Line 1: A single integer: N.</li>
<li>Lines 2..N+1: Each line contains a single integer: line i+1 describes the grumpiness of cow i.</li>
</ul>

<p>&nbsp;</p>

### 출력 

 <ul>
<li>Line 1: A single line with the minimal time required to reorder the cows in increasing order of grumpiness.</li>
</ul>

