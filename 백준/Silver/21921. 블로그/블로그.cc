
#include <bits/stdc++.h>
using namespace std;

vector<long long int>Visited;
long long int N,k,cnt;
long long int prefix_Visited,big = 0;
// 5 2
// 1 4 2 5 1
void sliding_window(){
  

  for(int i = 0 ; i < k ; i++)prefix_Visited+=Visited[i];
  big = prefix_Visited;
  cnt = 1;

  for(int i = 1 ; i < N-k+1; i++ ){
    // cout << prefix_Visited << endl;
    prefix_Visited += -Visited[i-1]+Visited[i+k-1];
    if(prefix_Visited==big)cnt++;
    if(prefix_Visited>big){
      big = prefix_Visited;
      cnt=1;
      
    }
  }
  if(big == 0 ) cout <<"SAD";
  else{
    cout << big <<"\n";
    cout << cnt;

  }
}
void init(){
  cin >> N >> k;
  for(int i = 0 ; i < N; i++){
    long long int temp;
    cin >> temp;
    Visited.push_back(temp);
  }
}
int main() {
  init();
  sliding_window();



}