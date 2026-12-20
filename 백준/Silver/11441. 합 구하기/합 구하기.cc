
#include <iostream>
#define int64 long long int

const int MAX = 100002;

using namespace std;

int prefix_sum[MAX];
int arr[MAX];
int qurey[MAX][2];
int n,m;

void init(){
    cin >> n;
    for(int i = 0 ; i < n ; i++){
        cin >> arr[i];
    }
    int f = 0;
    for(int i = 1 ; i <= n ; i++){
        f += arr[i-1];
        prefix_sum[i] = f;
    }
    cin >> m;
    for(int i = 0 ; i < m ; i++){
        cin >> qurey[i][0] >> qurey[i][1];
    }
}
void sol( ){
    
    for(int i = 0 ; i < m ; i++){
        int a = qurey[i][0] ; int b = qurey[i][1];
        int result = prefix_sum[b] - prefix_sum[a-1];
        cout << result<<"\n";
        
    }
}
int main(void){
    init();
    sol();
}
