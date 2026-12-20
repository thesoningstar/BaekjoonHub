#include<bits/stdc++.h>

using namespace std;
long long int x,y,k,n;
int main(void){
  int t = 0;
  cin >> t;
  while(t--){
    cin >> x >> y;
    y -= x;
    float r = pow(y,0.5);
    int D_r = round(r);
    if(r<=D_r) cout << D_r*2 -1;
    else cout << D_r*2;

    cout << "\n";
  }
}
