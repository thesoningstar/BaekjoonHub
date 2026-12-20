#include<bits/stdc++.h>

// 분할 정복 
using namespace std;
long long int a,b,n;


int main(void){
	ios::sync_with_stdio(false); cin.tie(NULL); cout.tie(NULL);
	cin >> n;
	for (int i = 0; i < n; i++) {
		cin >> a >> b;
		cout << "Case #" <<i+1<<": "<< a<<" + " <<b<<" = " << a + b<<"\n";
		
	}
	
}