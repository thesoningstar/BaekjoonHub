#include <iostream>
#include <string.h>
using namespace std;

char num[6];

int main() {
  while(1)
  {
    cin >> num;
    if(num[0] == '0')
    {
      break;
    }
    int flag = 0;
    for(int i = 0; i <strlen(num)/2;i++)
    {
        if(num[i] != num[strlen(num)-i-1])
        {
          flag =1;
        }
    }
    if(flag)
    {
      cout << "no\n";
    }
    else{
      cout <<"yes\n";
    }
    
  }
  
}