# [Silver V] 공포의 면담실 - 30088 

[문제 링크](https://acmicpc.net/problem/30088) 

### 성능 요약

메모리: 113084 KB, 시간: 208 ms, 언어: PyPy3, 점수: 100점

### 분류

그리디, 누적 합, 정렬

### 제출 일자

2025년 02월 22일 10:24:20

### 문제 설명

<p>한국정보기술진흥원의 직원들은 6개월에 한 번 씩 전 직원이 사장님과 일대일 면담을 진행한다.</p>

<p>진흥원에는 $N$개의 부서가 있는데, 부서에 소속된 모든 직원이 모두 면담을 마쳐야 해당 부서가 퇴근할 수 있다고 한다. 면담은 한 번에 한 명씩만 진행된다.</p>

<p>모든 부서의 퇴근 시간의 합이 최소가 되는 값을 구하시오.</p>

### 입력 

 <p>첫 번째 줄에 부서의 수 $N$ ($1 \le N \le 1000$)이 주어진다.</p>

<p>두 번째 줄부터 $N$개의 줄에 걸쳐서 부서별 직원의 수와 직원당 면담에 소요되는 시간이 공백으로 구분되어 주어진다. 단, 모든 부서의 직원 수의 합은 $1\,000\,000$명 이하이며, 직원당 면담에 소요 되는 시간은 $1$분 이상 $1\,000$분 이하의 정수이다.</p>

### 출력 

 <p>모든 부서의 퇴근하는 데 걸리는 시간의 합의 최솟값을 분 단위로 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>7</td><td class="subtask-body"><p>$N ≤ 2$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>29</td><td class="subtask-body"><p>직원 수의 합 $\le 1\,000$</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>64</td><td class="subtask-body"><p>추가 제한 없음</p>
</td></tr></tbody></table></div>

