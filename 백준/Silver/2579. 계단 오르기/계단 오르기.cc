#include<stdio.h>
#include<queue>

int num;
int up[100000];
int arr[100000];
int temp;
int big;

int  max(int a , int b)
{
    if(a < b){
        return b;
    }
    else{
        return a;
    }
}
void sol()
{
    up[0] = arr[0];
    up[1] = arr[0] + arr[1];
    up[2] = max(arr[0]+arr[2],arr[1]+arr[2]);
    
    
    for(int i = 3; i < num;i++)
    {
        up[i] = max(up[i-3] + arr[i-1] + arr[i], up[i-2] + arr[i]);
    }
    printf("%d\n",up[num-1]);
}
int main(void)
{
    scanf("%d",&num);
    for(int i = 0 ; i < num ; i++)
    {
        scanf("%d",&arr[i]);
    }
    sol();
}
