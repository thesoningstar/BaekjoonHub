#include <bits/stdc++.h>

using namespace std;


vector<int>down(500002);
vector<int>up(500002);
int down_accumulate[500002];
int up_accumulate[500002];

int N,H;
int big;
void input(){
  cin >> N >> H;
  for(int i = 0 ; i < N ; i++){
    int temp;
    cin >> temp;
    if(i%2==0)down[temp]++;
    else up[temp]++; 
  }
}
void cave_accumulate(){
  for(int i = H ; i > -1;i-- ){
    down_accumulate[i] +=down_accumulate[i+1]+down[i];
  }
  for(int i = 1 ; i <=H ; i++){
    up_accumulate[i] += up_accumulate[i-1] + up[H-i+1];
  }
}
int small = 0;
int main() {
  input();
  
  cave_accumulate();
  small = down_accumulate[1] + up_accumulate[1];
  for(int i = 1; i <= H ; i++){
    small = min(down_accumulate[i]+up_accumulate[i],small);
  }
  int cnt= 0;
  for(int i = 1 ; i <=H ; i ++){
    cnt+=(small == down_accumulate[i]+up_accumulate[i]);

  }
  cout << small << " "<<cnt ;
} 