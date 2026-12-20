#include<bits/stdc++.h>
using namespace std;
int n = 8;
int af,aff,cnt;
int main() {
   for(int i = 0 ; i < 8;i++){
     cin >> af;
     cnt += (abs(af-aff) == 1)&&i;
     aff = af;
   }
   if(cnt == 7 && af == 8)cout <<"ascending";
   else if(cnt == 7 && af == 1) cout << "descending";
   else cout << "mixed";
}