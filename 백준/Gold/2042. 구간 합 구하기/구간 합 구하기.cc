#include<bits/stdc++.h>

using namespace std;
typedef long long int ll;


ll n,m,k; 
const int max_num = 1e6 +1;

ll arr[max_num];
ll tree[4*max_num];

ll mikrtree(ll start, ll end , ll node){
  if(start == end ) return tree[node] = arr[start];
  ll mid = (start + end ) / 2;
  return tree[node] = mikrtree(start, mid , node *2) + mikrtree(mid +1,end, node *2+1);
}

ll find_tree_sum(ll start , ll end , ll node , ll left , ll right){
  //범위 박에 있는 경우 
  if (left > end || right < start) return 0;

  if(left<= start && right >= end) return tree[node];

  ll mid = (start + end ) / 2;
  return find_tree_sum(start,mid,node*2,left,right) + find_tree_sum(mid+1,end,node*2+1,left ,right);
}

void update(ll start , ll end , ll node , ll index , ll dif){

    //범위 밖에 있는 경우 
    if(index < start || index > end ) return;

    tree[node] += dif;

    if (start == end)  return;

    ll mid = (start + end)/ 2;

    update(start, mid , node * 2 , index , dif);
    update(mid +1 , end , node *2 +1 , index ,dif);
}

int main() {
   ios_base :: sync_with_stdio(false);
  cin.tie(NULL);
  cout.tie(NULL);
  cin >> n >>  m >> k;
  for(ll i = 0 ; i < n ; i++){
    ll a ; cin >> a;
    arr[i]  = a;
  }
  //구간 합 트리 생성 하기 
  mikrtree(0,n-1 , 1);

  for(ll i = 0 ; i < k + m ; i++ )
  {
    ll a,b,c; cin >> a >> b >>c;
    if(a == 1){
      ll temp = arr[b-1];
      arr[b-1] = c ;
      update(0,n-1,1,b-1,c - temp );
    }
    else cout << find_tree_sum(0,n-1,1,b-1,c-1)<<"\n";
  }
  
}
