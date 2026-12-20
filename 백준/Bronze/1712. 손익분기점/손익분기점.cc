#include<bits/stdc++.h>
using namespace std;
int A, B, C;
int lose;
int get;
int main(void)
{
	cin >> A >> B >> C;
	if (B >= C) cout << -1;
	else cout << (A / (C - B) + 1);
}