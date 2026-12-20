#include<bits/stdc++.h>
using namespace std;
int arr[10010],n,sum,i;
int main(void){
    cin >> n;
    for(int i = 0 ; i < n ; i++)cin>>arr[i];
    sort(arr,arr+n);
    for( i = 0 ; i < n-1 ; i++){
        if(arr[i+1] <= 0 ){
            sum+= arr[i]*arr[i+1];
            i++;
        }
        else{
            break;
        }
    }
    for(int j = n-1 ; j  >= i ; j--)
    {
        if(arr[j-1] > 1){
            sum+= arr[j]*arr[j-1];
            j--;
        }
        else{
            sum+= arr[j];
        }
    }
    cout << sum;
}