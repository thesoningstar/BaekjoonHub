#include<stdio.h>
#include<stdlib.h>
int** arr;
int n, m = 0;
int que[10001];
int tail;
int head;
int visit[100][100];
int check[100][100];
int xcur[4] = { 0 , 1  , -1 , 0 };
int ycur[4] = { -1 ,0 , 0  ,1 };
void enque(int v)
{
	if ((tail + 1) % 10001 == head)
	{
		return;
	}
	que[tail] = v;
	tail = (tail + 1) % 10001;
	return;
	
}
int deque()
{
	if (head == tail)
	{
		return -111;
	}
	int temp = -1;
	temp = que[head];
	head = (head + 1) % 10001;
	return temp;
}
void findnext()
{
	int x = deque();
	int y = deque();
	for (int i = 0; i < 4 ;i++)
	{
		if (x + xcur[i] < 0 || y + ycur[i] < 0  || x + xcur[i] > n -1||  y + ycur[i] > m -1 )
		{
			continue;
		}
		if (arr[x + xcur[i]][y + ycur[i]] == 1 && visit[x + xcur[i]][y + ycur[i]] == 0)
		{
			enque(x + xcur[i]);
			enque(y + ycur[i]);
			visit[x + xcur[i]][y + ycur[i]] = 1;
			check[x + xcur[i]][y + ycur[i]] = check[x][y] + 1;
			//printf("%d %d \n ", x + xcur[i], y + ycur[i]);
		}
	}

	return;
}
void StartBFS(void)

{
	enque(0);
	enque(0);
	visit[0][0] = 1;
	
	while (!(head == tail))
	{
		findnext();
	}
	return;
}

int main(void)
{


	scanf("%d %d", &n, &m);
	
	arr = (int **)malloc(sizeof(int*) * n);
	for (int i = 0; i < n; i++)
	{
		arr[i] = (int*)malloc(sizeof(int) *m);
	}
	for (int i = 0; i < n; i++)
	{
		for (int j = 0; j < m; j++)
		{
			scanf("%1d", &arr[i][j]);
		}
	}
	

	StartBFS();
	printf("%d", check[n-1][m-1]+1);
	return 0;
}