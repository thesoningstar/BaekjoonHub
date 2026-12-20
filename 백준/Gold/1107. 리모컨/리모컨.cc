#include<bits/stdc++.h>

using namespace std;
vector<int>button;
int num;
int arr[10];
int digit_num;
void init_sol(){
    cin >> num;
    int m;
    cin >> m;
    for(int i = 0 ; i < m ; i++){
        int temp;
        cin >> temp;
        arr[temp] = 1;
    }
    for(int i = 0 ; i < 10 ; i++){
        if(arr[i] == 0)button.push_back(i);
    }

}
int find_digit(int temp){
    int cnt = 0;
    while(temp/=10)cnt++;
    return cnt;
}
//num 의 값을 이용하여 최소 버튼수를 구하는 코드 
//k 개의 수를 이용하여 num_num를 만들어 내는 코드 
int small=5000000;
int temp2=0;

void maker_number(int new_num,int cnt)
{   
    
    if((abs(num - new_num)+cnt < small) && (cnt != 0)){
        small = abs(num-new_num)+cnt;
        temp2 = new_num;


    }
    if(cnt > digit_num+1) return;
    for(int i = 0 ; i < button.size() ; i++){
        maker_number(new_num*10+button[i],cnt+1);
    }
    
}
int main(void){
    
    init_sol();
    digit_num = find_digit(num);
    maker_number(0,0);
    small = min(small,abs(100-num));
    cout <<  small ;
    
}