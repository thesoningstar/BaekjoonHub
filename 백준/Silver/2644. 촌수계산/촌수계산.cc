#include<stdio.h>
#include<queue>

int N;
int M;
int a, b;
int d,c;
int arr[105][105];
int temp;
int check[105];


void sol()
{
	std::queue<int>q;
	q.push(d);	
	while (q.empty() != 1)
	{
		temp = q.front();
		q.pop();
		

		for (int i=1; i <N+1; i++) 
		{
			if (arr[temp][i] == 1)
			{
				q.push(i);
				arr[temp][i] = 0;
				arr[i][temp] = 0;
				check[i] = check[temp] + 1;

				if (i == c)
				{
					printf("%d", check[i]);
					return;
				}
			}

		}
		
	}
	printf("-1");

}



int main(void)
{
	scanf("%d", &N);
	scanf("%d %d",&d, &c);
	scanf("%d", &M);
	for (int i = 0; i < M; i++)
	{
		scanf("%d %d",&a,&b );
		arr[a][b] = 1;
		arr[b][a] = 1;
	}
	sol();
}