#include<stdio.h>
#include<stdlib.h>

int top = -1;
int stack[1001];
int que[1001];
int graph[1001][1001];
int finish[1001];
int finish2[1001];
int vertexnum;
int vertexline;
int BFSnum;
int cur;
int head = 0;
int tail = 0;

void push(int vertex)
{
	if (top == 1000)
	{
		printf("stack is full");
		return;
	}
	top++;
	stack[top] = vertex;
	return;
}
int pop()
{
	if (top == -1)
	{
		printf("stack is nono");
	}
	int temp = 0;
	temp = stack[top];
	top--;
	return temp;
}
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


int graphfind(int ver)
{
	int i = 0;
	while (1)
	{
		i++;
		if (graph[ver][i] == 1 && finish[i] == 0)
		{
			
				push(i);
				printf(" %d", i);
				finish[i] = 1;
				cur = i;
				return 1;
			}
		
		if (i == vertexnum)
		{
			pop();
			return 0;
		}	
	}
	return 0 ;
}


int Bgraphfind(int ver)
{
	int i = 0;
	while (1)
	{
		i++;
		if (graph[ver][i] == 1 && finish2[i] == 0)
		{
			enque(i);
			printf(" %d", i);
			finish2[i] = 1;
		}
		
		if (i == vertexnum )
		{
			return 0;
		}
	}
	return 0;
}


void DFS(int startvertex)
{
	push(startvertex);
	finish[startvertex] = 1;
	printf("%d",startvertex);
	cur = startvertex;
	while (1)
	{	
		if (graphfind(cur) == 0)
		{
			cur = stack[top];
		}

		if (top == -1)
		{
			break;
		}
	}
}

void BFS(int starvertex)
{
	enque(starvertex);
	finish2[starvertex] = 1;
	printf("%d", starvertex);
	Bgraphfind(starvertex);
	while (1)
	{	
			Bgraphfind(deque());
		if (head == tail )
		{
			break;
		}
	}
}
int main(void)
{
	int vertex1;
	int vertex2;
		scanf("%d %d %d", &vertexnum, &vertexline, &BFSnum);
		for (int i = 1; i <= vertexline; i++)
		{
			scanf("%d %d", &vertex1, &vertex2);
			if ((0 < vertex1 && vertex1 <vertexnum+1) || (0 < vertex2 && vertex2 < vertexnum + 1))
			{
				graph[vertex1][vertex2] = 1;
				graph[vertex2][vertex1] = 1;
			}
			}
		DFS(BFSnum);
		printf("\n");
		BFS(BFSnum);
}
