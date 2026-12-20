# [Gold V] 재미있는 파이프 퍼즐 - 32964 

[문제 링크](https://acmicpc.net/problem/32964) 

### 성능 요약

메모리: 130364 KB, 시간: 124 ms, 언어: PyPy3, 점수: 100점

### 분류

그래프, 그래프 탐색

### 제출 일자

2025년 02월 14일 19:14:15

### 문제 설명

<p>진흥이는 재미있는 파이프 퍼즐을 풀고 있습니다. 이 퍼즐은 세로 $2$칸, 가로 $N$칸 크기입니다. 위에서 $i$번째이고 왼쪽에서 $j$번째인 칸은 $(i, j)$라고 표시합니다.</p>

<p>$(1, 1)$과 $(2, N)$을 제외한 각 칸에는 파이프가 하나씩 설치되어 있습니다. 파이프는 <code>I</code>자형 파이프와 <code>L</code>자형 파이프의 두 종류가 있습니다. 진흥이는 이 파이프들을 제자리에서 적절히 회전시켜 $(1, 1)$에서 $(2, N)$까지 파이프를 연결하려고 합니다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/b412a304-f34f-492f-af88-f6b56d8e6d77/-/preview/" style="width: 235px; height: 145px;"></p>

<p style="text-align: center;">그림 1. <code>I</code>자형 파이프는 회전시켜서 위의 두 모양을 만들 수 있습니다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/e89d7420-c4cb-41ef-b41a-e86d0e2b5a8e/-/preview/" style="width: 474px; height: 150px;"></p>

<p style="text-align: center;">그림 2. <code>L</code>자형 파이프는 회전시켜서 위의 네 모양을 만들 수 있습니다.</p>

<p>각 칸마다 설치된 파이프의 종류가 주어질 때, 진흥이를 도와서 $(1, 1)$에서 $(2, N)$까지 파이프를 연결할 수 있는지 판단합시다.</p>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/a30acf12-536d-4a56-9cce-c696273e8a90/-/preview/" style="width: 593px; height: 238px;"></p>

<p style="text-align: center;">그림 3. $(1, 1)$에서 $(2, N)$까지 파이프를 연결한 한 가지 경우입니다.</p>

### 입력 

 <p>첫 번째 줄에 퍼즐의 가로 칸 수 $N$이 주어집니다.</p>

<p>두 번째 줄에 위쪽 칸들의 파이프 종류를 나타내는 길이 $N$의 문자열이 주어집니다.</p>

<p>세 번째 줄에 아래쪽 칸들의 파이프 종류를 나타내는 길이 $N$의 문자열이 주어집니다.</p>

<p>각 문자열에서 $(1, 1)$과 $(2, N)$에는 <code>X</code>가 대신 주어지며, <code>I</code>자형 파이프는 <code>I</code>로, <code>L</code>자형 파이프는 <code>L</code>로 주어집니다.</p>

### 출력 

 <p>파이프를 적절히 회전시켜 $(1, 1)$에서 $(2, N)$까지 파이프를 연결할 수 있으면 <code>YES</code>를, 불가능하면 <code>NO</code>를 출력합니다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>5</td><td class="subtask-body"><p>모든 칸에 <code>L</code>자형 파이프가 없습니다.</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>8</td><td class="subtask-body"><p>모든 칸에 <code>I</code>자형 파이프가 없습니다.</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>30</td><td class="subtask-body"><p>$(2, 1)$에는 <code>I</code>자형 파이프가 있습니다.</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>57</td><td class="subtask-body"><p>추가 제약 조건이 없습니다.</p>
</td></tr></tbody></table></div>

