#include<bits/stdc++.h>

using namespace std;

int N;
vector<int>t;
vector<int>p;
int big;


void work(int day,int money){

  if(day > N-1){ 
    big = max(big,money);
    return;
    }
  work(day+1,money);
  if(day+t[day]<=N)
    work(day+t[day],money+p[day]);
}
int main(){
  cin >> N;
  for(int i = 0; i < N ; i++){
    int a , b;
    cin >> a >> b;
    t.push_back(a);
    p.push_back(b);
  }
  work(0,0);
  cout << big;
}