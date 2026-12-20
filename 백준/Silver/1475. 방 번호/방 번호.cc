#include<stdio.h>


int chack[10] = { 0,1,2,3,4,5,6,7,8,9 };
int flag[10];
int num[100];
int main()
{
	int room;
	int kk = 0;
	int i = 0;
	scanf("%d", &room);

	while (1)
	{
		num[i] = room % 10;
		room = room / 10;
		i++;
		if (room < 1)
		{
			break;
		}
	
	 }
	for (int j = 0; j < 10; j++)
	{
		for (int k = 0; k < i ;k++)
		{
			if (num[k] == chack[j])
			{
				flag[j]++;
			}
		}
	}
	flag[10] = flag[6] + flag[9];
	flag[6] = 0;
	flag[9] = 0;
	if (flag[10] % 2 != 0)
	{
		flag[10] = flag[10] + 1;
	}
	flag[10] = flag[10] / 2;


	for (int j = 0; j <= 10; j++)
	{
		if (flag[j] > kk)
		{
			kk = flag[j];
		}
	}

	printf("%d\n", kk);




	


}