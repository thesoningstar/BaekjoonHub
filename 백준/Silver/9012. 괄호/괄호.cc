#include<bits/stdc++.h>
#include<string.h>
using namespace std;
string str;
int t;
int st;
string sol()
{
	st = 0;
	for (int i = 0; i < str.length(); i++)
	{
		if (str[i] == '(')st++;
		else st--;
		if (st < 0) return "NO\n";
	}
	return st == 0 ? "YES\n" : "NO\n";
}

int main()
{
	cin >> t;
	for (int i = 1; i <= t; i++) {
		cin >> str;
		cout << sol();
	}
}