#include <bits/stdc++.h>
using namespace std;

vector<long long int>pay;
long long int n,m;
long long int big_money;
void Find_big_pay(){
  long long int money = 0;
  for(long long int i = 0 ; i < m ; i++){
    money += pay[i];
  }
  big_money = money;
  for(long long int i = 1; i < n-m ; i++){
    money -=pay[i-1];
    money += pay[i+m-1];
    big_money = max(big_money,money);
  }
  cout << big_money;
}
int main() {
  cin >> n >> m;
  for(long long int i = 0; i < n ; i++){
    long long int temp;
    cin >> temp;
    pay.push_back(temp);
  }
  Find_big_pay();
} 