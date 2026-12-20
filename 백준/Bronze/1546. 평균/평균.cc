#include<bits/stdc++.h>

// 분할 정복 
using namespace std;
float a, b[10000], n, big,k ;
int main(void){
	ios::sync_with_stdio(false); cin.tie(NULL); cout.tie(NULL);
	cin >> n;
	for (int i = 0; i < n; i++)
	{
		cin >> a;
		b[i] = a;
		if (big < a) big = a;
	}
	for (int i = 0; i < n; i++)
	{
		k += b[i] / big * 100;
	}
	cout << k / n;
}