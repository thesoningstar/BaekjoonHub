#include<bits/stdc++.h>

using namespace std;
int n,k,sum;
string str;
int main(void){
	ios::sync_with_stdio(false); cin.tie(NULL); cout.tie(NULL);
	cin >> n;
	for (int i = 0; i < n; i++)
	{
		k = 0;
		sum = 0;
		cin >> str;
		for (int j = 0; j < str.length(); j++)
		{
			if (str[j] == 'O')k++;
			else k = 0;
			sum += k;
		}
		cout << sum << "\n";
	}

}