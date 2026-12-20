#include<queue>
#include<iostream>

using namespace std;

queue<int>q;
int n,k;
int main() {
  cin >> n >> k;
  for(int i = 1; i<= n ;i++){
    q.push(i);
  }
  int cnt = 0;
  cout << "<";
  while(q.size() != 1){
    for(int i = 0 ; i < k-1; i++){
      q.push(q.front());
      q.pop();
    }
    cout << q.front() <<", ";
    q.pop();
  }
  cout <<q.front() <<">";
}