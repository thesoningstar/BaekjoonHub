#include <bits/stdc++.h>

using namespace std;
int n;
int k;
string str;
int cnt;
void sol()
{
    for(int i = 0 ; i < n ; i++)
    {
        if(str[i] == 'H' || str[i] == 'S')continue;
        for(int j =-k ;  j < k+1 ; j++)
        {
            if(i+j<0 || i+j>n-1)continue;

            if(str[i+j] == 'H'){
                cnt++;
                str[i+j] = 'S';
                break;
            }
        }
        
    }
    cout << cnt;
}
int main() {
    cin >>  n >> k;
    cin >> str;

    sol();

}