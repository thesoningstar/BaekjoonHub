#include<bits/stdc++.h>
using namespace std;
int n;
int num;
string str;

void sol()
{
    cin >> num >> str;
    
        for(int j = 0 ; j < str.length();j++)
        {
            for(int i = 0 ; i < num; i++)cout << str[j];
            
        }
    cout<< "\n";
}
int main(){
    cin >> n;
    for(int i = 0 ; i < n ; i++)
    {
        sol();
    }
}