#include<stdio.h>
#include<queue>

int num;
int arr[1000];
 

void sol()
{
    arr[1] = 1;
    arr[2] = 3;
    arr[3] = 5;
    arr[4] = 11;
    for (int i = 5; i <= num; i++)
    {
        arr[i] = arr[i - 1] + arr[i - 2] * 2;
        arr[i] %= 10007;
    }
    printf("%d", arr[num]);
}

int main(void)
{
    scanf("%d", &num);
    sol();
}