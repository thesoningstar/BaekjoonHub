#include<bits/stdc++.h>
using namespace std;

string num;
int arr[100];
int main(){
    for(int i = 0 ; i < 100; i++){
        arr[i] = -1;
    }
    cin >> num;
    
    for(int i = 0 ; i < num.length();i++){
        if (arr[num[i]-97] == -1)arr[num[i]-97] = i;
    }
    for(int i =0 ; i < 26 ; i++)cout<<arr[i]<<" ";
}