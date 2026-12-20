#include<bits/stdc++.h>
using namespace std;
    int n;
    int arr[10001] = {0};
  
    int reright[2];
    int rerilent[2];
   
void rever(int arr[], int left, int right)
{
    if(left < right)
    {
        swap(arr[left],arr[right]);
        rever(arr,left+1,right-1);
    }
}

int main()
{
    int temp[10001] = {0};
    int left = -1,right = -1;
    int count = 0;
    cin>>n;
    for(int i=1;i<=n;i++)
    {
        cin>>arr[i];
        temp[i] = arr[i];
    }

    for(int i=1; i<=n; i++)
    {
        //위치와 다른숫자의 시작 경우
        if(arr[i] != i && left == -1)
        {
            left = i;
            reright[count] = i;
            continue;
        }
        else if(arr[i] == left)
        {
            right = i;
            rerilent[count] = i;
            count++;
            rever(arr,left,right);

            left = -1;
            right = -1;
            i = 1;
        }
    }

    if(count > 2)
    {
        count = 0;
        for(int i=n; i>0; i--)
        {
            //위치와 다른숫자의 시작 경우
            if(temp[i] != i && right == -1)
            {
                right = i;
                rerilent[count] = i;
                continue;
            }
            else if(temp[i] == right)
            {
                left = i;
                reright[count] = i;
                count++;
                rever(temp,left,right);

                right = -1;
                i = n;
            }
        }
    }
    if(count == 2)
    {
        cout<<reright[0]<<" "<<rerilent[0]<<"\n";
        cout<<reright[1]<<" "<<rerilent[1]<<"\n";
    }
    else if(count == 1)
    {
        cout<<reright[0]<<" "<<rerilent[0]<<"\n";
        cout<<1<<" "<<1<<"\n";
    }
    else if(count == 0)
    {
        cout<<1<<" "<<1<<"\n";
        cout<<1<<" "<<1<<"\n";
    }

    return 0;
}