#include<bits/stdc++.h>
using namespace std;
int arr[200];
string str;
int big,cnt,idx;
int main(){
    cin >> str;
    for(int i = 0 ; i < str.length();i++)arr[(int(str[i])+(int(str[i])>96)*-32)-65]++;
    for(int i = 0 ; i < 26;i++){
        if(big < arr[i]){
            big = arr[i];
            idx = i;
        }
    }
    for(int i = 0 ; i < 26 ; i++)cnt += (big == arr[i]); 
    if(cnt > 1)cout << "?";
    else cout << char(idx+65); 
}