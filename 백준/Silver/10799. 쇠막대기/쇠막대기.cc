#include<stdio.h>
#include<string.h>
#include<stack>

char str[100005];
int S;
int cnt;

void sol()
{
	int len = strlen(str);
	for (int i = 0; i < len ; i++)
	{
		if (str[i] == '(')
		{
			S++;
			cnt++;
		}

		else
		{
			if (str[i - 1] == '(')
			{
				S--;
				cnt--;
				cnt += S;
			}
			else
			{
				S--;
			}

		}
	}


}
int main(void)
{
	scanf("%s", str);
	sol();
	printf("%d", cnt);

}