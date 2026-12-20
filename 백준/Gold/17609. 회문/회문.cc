#include<bits/stdc++.h>
using namespace std;
string str;
string temp;
int n;
int P_palin(int i)
{
    temp = str;
    temp.erase(i,1);
    int len = temp.length();
    for(int i = 0 ; i < len/2; i++)
    {
        if(temp[i] != temp[len-i -1])
        {
            return 1;
        }
    }
    return 0;
}
int Palin()
{
    int len = str.length();
    for(int i = 0; i <len/2 ;i++)
    {
        if(str[i] != str[len-i-1])
        {  
            if(!P_palin(i))return 1;
            if(!P_palin(len-i-1))return 1;
            return 2;
        }
    }
    return 0;
}

int main(){
    cin >> n;
    for(int i = 0 ; i < n ;i++)
    {
        cin >> str;      
        cout << Palin()<<"\n";
    } 
}