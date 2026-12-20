#include<stdio.h>
    
int num[10];
int check[42];
int cnt;
int sol()
{
    for(int i = 0 ; i < 10 ; i++)
    {
        if(check[num[i] % 42] == 0)
        {
            cnt++;
            check[num[i] % 42] = 1;
        }
    }
    return cnt;
}
int main(void)
{
    for(int i = 0 ; i < 10 ; i ++)
    {
        scanf("%d",&num[i]);
    }
    printf("%d",sol());
}
