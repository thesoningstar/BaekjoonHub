#include<stdio.h>
#include<stdlib.h>
int que[1000001];

int tail;
int head;
int n,m;
int **arr;
int xcur[4] = { 1 , 0 , -1 ,0 };
int ycur[4] = { 0 , 1 , 0 , -1 };
int visit[1000][1000];
int check[1000][1000];
void enque(int v)
{
	if ((tail + 1) % 1000001 == head)
	{
		return;
	}
	que[tail] = v;
	tail = (tail + 1) % 1000001;
	return;
}
int deque()
{
	if (head == tail)
	{
		return -11;
	}
	int temp = -1;
	temp = que[head];
	head = (head + 1) % 1000001;

	return temp;
}
void startBFS()
{
	while (!(head == tail))
	{
		int x = deque();
		int y = deque();
		for (int i = 0; i < 4; i++)
		{
			if (x + xcur[i] < 0 || x + xcur[i] > n - 1 || y + ycur[i] < 0 || y + ycur[i]> m - 1)
			{
				continue;
			}
			if (arr[x + xcur[i]][y + ycur[i]] == 0 && visit[x + xcur[i]][y + ycur[i]] == 0)
			{
				enque(x + xcur[i]);
				enque(y + ycur[i]);
				arr[x + xcur[i]][y + ycur[i]] = 1;
				visit[x + xcur[i]][y + ycur[i]] = 1;
				check[x + xcur[i]][y + ycur[i]] = check[x][y] + 1;
			}
		}
	}
}
void printBFS()
{
	int small = -1;
	for (int i = 0; i < n; i++)
	{
		for (int j = 0; j < m; j++)
		{
			if (check[i][j] > small)
			{
				small = check[i][j];
			}
			if (arr[i][j] == 0)
			{


				printf("%d\n", -1);
				return;
			}
		}
	}

	printf("%d\n", small);

	return;
}
void tomato()
{
	int cnt = 0;
	for (int i = 0; i < n; i++)
	{
		for (int j = 0; j < m; j++)
		{
			if (arr[i][j] == 1)
			{
				enque(i);
				enque(j);
				visit[i][j] = 1;
				cnt++;
				//printf("%d %d \n ", i, j);
			}
			if (cnt == n * m)
			{
				printf("%d\n", 0);
				return;
			}
		}
	}
	startBFS();
	printBFS();

}

int main(void)
{
	

		scanf("%d %d", &m, &n);
		arr = (int**)malloc(sizeof(int*) * n);
		for (int i = 0; i < n; i++)
		{
			arr[i] = (int*)malloc(sizeof(int) * m);
		}
		for (int i = 0; i < n; i++)
		{
			for (int j = 0; j < m; j++)
			{
				scanf("%d", &arr[i][j]);
			}
		}


		tomato();
		
	
	return 0;
}