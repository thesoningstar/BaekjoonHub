#include <iostream>
#include<stack>
#include<string>
using namespace std;

stack<char>L;
stack<char>R;
string str;
int T;

// L	커서를 왼쪽으로 한 칸 옮김 (커서가 문장의 맨 앞이면 무시됨)
// D	커서를 오른쪽으로 한 칸 옮김 (커서가 문장의 맨 뒤이면 무시됨)
// B	커서 왼쪽에 있는 문자를 삭제함 (커서가 문장의 맨 앞이면 무시됨)
// 삭제로 인해 커서는 한 칸 왼쪽으로 이동한 것처럼 나타나지만, 실제로 커서의 오른쪽에 있던 문자는 그대로임
// P $	$라는 문자를 커서 왼쪽에 추가함
void sol()
{
  for(int i = 0 ; i <str.size(); i++)L.push(str[i]);
  
  while(T--){
    char temp;
    cin >> temp;
    if(temp == 'L' && !L.empty()){
      R.push(L.top());
      L.pop();
    }
    if(temp == 'D' && !R.empty()){
      L.push(R.top());
      R.pop();
    }
    if(temp == 'B' && !L.empty() ) L.pop();
    if(temp == 'P'){
      cin >> temp;
      L.push(temp);
    }
  }
  while(!L.empty()){
    R.push(L.top());
    L.pop();
  }
  while(!R.empty()){
    cout << R.top();
    R.pop();
  }
}
int main() {
  cin >> str;
  cin >> T;
  sol();
}