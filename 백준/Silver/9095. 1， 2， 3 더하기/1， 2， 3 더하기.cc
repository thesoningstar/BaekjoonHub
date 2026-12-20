#include<stdio.h>

int arr[10000];
int num = 0;
int n[10000];
int big;
void sol()
{
    arr[1] = 1;
    arr[2] = 2;
    arr[3] = 4;
    arr[4] = 7;
        for(int  j = 5 ; j <= big ; j++)
        {
            arr[j] = arr[j-1] + arr[j-2] + arr[j-3];
        }
    for(int i = 0; i < num;i++)
    {
        printf("%d\n",arr[n[i]]);
    }
}

int main(void)
{
    scanf("%d",&num);
    for(int i = 0; i < num ; i++)
    {
        scanf("%d",&n[i]);
        if(big <n[i])
        {
            big = n[i];
        }
    }
    sol();
}
