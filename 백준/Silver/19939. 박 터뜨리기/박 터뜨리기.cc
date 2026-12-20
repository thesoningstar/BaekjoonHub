#include <iostream>

using namespace std;
int n, k;
int min_n;
int main() {
    cin >> n >> k;
    min_n = k*(k+1)/2;
    if(n < min_n)cout << -1;
    else cout << k- ((n-min_n)%k == 0);
}