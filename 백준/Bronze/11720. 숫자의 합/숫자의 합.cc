#include<bits/stdc++.h>
using namespace std;

string num;
int sum;
int main(){
    int n= 0;
    cin >> n >>num;
    for(int i = 0 ; i < n;i++)
    {
        sum += num[i] - '0' ;
    }
    cout<< sum;
}