#include<stdio.h>
#include<algorithm>

int a[50] = {0,5000000,3000000,2000000,500000,300000,100000,};
int b[50] = {0,5120000,2560000,1280000,640000,320000,};

int sol(int n)
{
	if (21 < n || n ==0)
	{
		return 0;
	}
	for (int i = 0; i < 21; i++){
		n = n - i;
		if(n  <= 0){
			return i;
		}
	}
}int sol_2(int n)
{
	int cnt = 0;
	if (n == 0 || n > 31){
		return 0;
	}
	for (int i = 1; i < 33 ; i = i * 2){
		cnt++;
		n = n - i;
		if (n <= 0) {
			return cnt;
		}
	}
}
int main(void)
{
	int n = 0;	
	int num1,num2;
		scanf("%d", &n);
		for (int i = 0; i < n; i++)
		{
			scanf("%d %d", &num1, &num2);
			printf("%d \n", a[sol(num1)] +b[sol_2(num2)]);
		}	
}