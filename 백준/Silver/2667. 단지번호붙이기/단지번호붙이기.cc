#include<stdio.h>
#include<stdlib.h>
int head;
int tail;
int que[100000];
int visit[26][26];
int x[4] = { 0 , 0 , 1 , -1  };
int y[4] = { 1 , -1 , 0 , 0 };
int height;
int** arr;
int apartnum[1000];
int apart= 0;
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
	int temp = -1;
	if (head == tail)
	{
		return -11;
	}
	temp = que[head];
	head = (head + 1) % 10001;

	return temp;
}
void findBFS(int i, int j)
{	
 
	enque(i);
	enque(j);
	int xcur = -1;
	int ycur = -1;
	visit[i][j] = 1;
	apartnum[apart]++;
	while (1)
	{
		xcur = deque();
		ycur = deque();
		
		for (int k = 0; k < 4; k++)
		{
			if(xcur + x[k] < 0  || xcur + x[k] >= height)
			{			
				continue;
			}
			if (ycur + y[k] < 0 || ycur + y[k]  >=height)
			{
				continue;
			}
			if (arr[xcur + x[k]][ycur + y[k]] == 1 && visit[(xcur + x[k])][(ycur + y[k])] == 0)
			{
				enque(xcur + x[k]);
				enque(ycur + y[k]);
				visit[(xcur + x[k])][(ycur + y[k])] = 1;
				apartnum[apart]++;			
			}
		}
		if (head == tail)
		{
			return;
		}
	}
}
int findnode()
{
	for (int i = 0; i < height ; i++)
	{
		for (int j = 0; j < height; j++)
		{
			if (arr[i][j] == 1 && visit[i][j] == 0)
			{		
				apart++;
				findBFS(i,j);
					
			}
		}
	}
	return 0;
}
void startBfS()
{
	while (1)
	{
		if (findnode() == 0)
		{
			printf("%d\n", apart);
			for (int i = 1;  i <= apart; i++)
			{
				for (int j = i ;j <= apart; j++)
				{
					if (apartnum[i] > apartnum[j])
					{
						int tem = apartnum[i];
						apartnum[i] = apartnum[j];
						apartnum[j] = tem;
						
					}
					
				}
				printf("%d\n", apartnum[i]);
			}
			break;
		}
	}
}
int main(void)
{
	scanf("%d", &height);

	arr = (int**)malloc(sizeof(int*) * height);
	for (int i=0; i < height; i++)
	{
		arr[i] = (int*)malloc(sizeof(int) * height);
	}
	for (int i = 0; i < height; i++)
	{
		for (int j = 0; j < height; j++)
		{
			scanf("%1d", &arr[i][j]);
		}
	}
	startBfS();
}

