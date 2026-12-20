#include<iostream>
#include<vector> 

using namespace std;
vector <int> arr;
int prefix[100002];

int main(void){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m ; 
    cin >> n >> m; 
    for(int i = 0; i < n ; i++){
        int data = 0 ;
        cin >> data; 
        arr.push_back(data);
    }
    int base = 1;
    for(int i = 0; i < m-1 ;i++){
        base = (base * 2) % 998244353;
    }
    
    for(int i = 0 ; i < m ; i++){
        int a, b; 
        cin >> a >> b;
        a -= 1;
        b -= 1; 
        prefix[a] += 1;
        prefix[b+1] -= 1;
    }
    for(int i = 1 ; i < n+1; i++){
        prefix[i] += prefix[i-1]; 
    }
    long long int total = 0; 
    for(int i = 0; i < n ; i++){
        if(prefix[i] > 0){
            total = (total + base) % 998244353;          // 덮인 칸: 2^(m-1)
        }
        else if(arr[i] == 1){
            total = (total + 2LL * base) % 998244353;    // 안 덮인 1: 2^m
        }
    }
    cout << total;
}