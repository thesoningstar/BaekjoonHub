#include <bits/stdc++.h>


using namespace std;

char arr[104][104];
int n;
int lie_down_cnt;

void Lie_Down(){
    int cnt = 0;
    for(int i = 0 ; i  < n ; i++){
        for(int j = 0 ; j < n ; j++){
            if(arr[i][j] == '.'){
                cnt++;
            }
            else{
                if(cnt >= 2)lie_down_cnt++;
                cnt = 0;
            }
        }
        if(cnt >= 2)lie_down_cnt++;
        cnt = 0;        
    }
    cout << lie_down_cnt<<" ";
    lie_down_cnt = 0;
    for(int i = 0 ; i  < n ; i++){
        for(int j = 0 ; j < n ; j++){
            if(arr[j][i] == '.'){
                cnt++;
            }
            else{
                if(cnt >= 2)lie_down_cnt++;
                cnt = 0;
            }
        }
        if(cnt >= 2)lie_down_cnt++;
        cnt = 0;        
    }
    cout << lie_down_cnt;
    
}
int main() {
    cin >> n;
    for(int  i = 0 ; i < n ; i++){
        string temp;
        cin  >> temp;
        for(int j = 0 ; j < n ; j++){
            arr[i][j] = temp[j];
        }
    }
    Lie_Down();
    
} 