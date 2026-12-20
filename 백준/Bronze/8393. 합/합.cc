#include<bits/stdc++.h>

// 분할 정복 
using namespace std;
long long int a,b,n;


int main(void){
	cin >> n;
	for (int i = 1; i <= n; i++) {
		a += i;
	}
	cout << a;
}