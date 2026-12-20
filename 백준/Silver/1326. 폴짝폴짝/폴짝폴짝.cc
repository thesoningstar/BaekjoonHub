#include <bits/stdc++.h>

using namespace std;
int N;
int a, b;
int stone[10005];
int c[10005];
int BFS(){
    queue<pair<int,int>>q;
    q.push(make_pair(a,0));
    c[a] =1;
    while(!q.empty()){
       int idx = q.front().first;
       int cnt = q.front().second;
       q.pop();
       int jump_size = stone[idx];
       if(idx == b) return cnt;
       for(int i = 1 ; i <= N ; i++){
           if(c[i])continue;      
          if(idx%stone[idx] == i % stone[idx]){
              c[i] = 1;
              q.push(make_pair(i,cnt+1));
          }
       }
    }
    return -1;
}
int main() {
    cin >> N;
    for(int i = 1 ; i <= N ; i++)cin >> stone[i];
    cin >> a >> b;
    cout << BFS();
} 