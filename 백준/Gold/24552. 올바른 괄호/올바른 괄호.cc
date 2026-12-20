#include <iostream>
#include<string>

using namespace std;

//올바른 괄호 
//(()))
string S;
int open_braket;
int close_braket;

int main() {
 cin >> S;
  for (auto i : S){
    if(i == '(')open_braket++;
    else close_braket++;
  }
  //어긋난 braket 를 발견 했다면 제거 . 그 때 추가되는 braket의 개수는 올바른 (의 개수 의 값과 같다.
  int cnt =  0;
  int check_prefix = 0;
  if(open_braket<close_braket){
    for(int i = 0 ; i < S.size(); i++){
        if(S[i] == '(')cnt++;
        else{
          if(cnt>0){
            cnt--;
            check_prefix++;
            }
          else{
            cout << check_prefix +1;
            break;
          }
        }
      }
    }
  else{
    
    for(int i = S.size()-1 ; i > -1 ; i--){

      if(S[i] == ')')cnt++;
      else{
        if(cnt > 0){
          cnt--;
          check_prefix++;
        }
        else{
          cout << check_prefix +1;
          break;
        }
      }
    }
  }
 
}