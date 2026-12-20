#include<bits/stdc++.h>
using namespace std;

string str;
int n,cnt;

int sol(){
    int arr[100] = {0,};
    for(int i = 0 ; i < str.length();i++){
        int temp = str[i]-97;
        if(i >0){
            if(str[i-1] == str[i])
            {
                continue;
            }
        }
          arr[temp]++;
          if(arr[temp]>1)
          {
              return 0;
          }

        
    }
    return 1;
}
int main() {
    cin >> n;
    for(int i = 0 ; i  < n ; i++)
    {
        cin >> str;
        cnt+= sol();
    }
    cout << cnt;
}