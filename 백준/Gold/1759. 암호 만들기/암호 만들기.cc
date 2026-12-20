#include <bits/stdc++.h>
using namespace std;

vector<string>v;
int check[20];
int l,c;

int Check_Vowel_Or_Consonant(string t){
  if(t == "a" || t == "e" || t == "i" || t == "o"|| t == "u" ){
    return 1;
  }
  else return 0;
}

void Find_Secret_Code(int idx,string k,int consonant_cnt,int vowel_cnt,int cnt){
  if(cnt == l){
    if(consonant_cnt >=2  && vowel_cnt >=1)cout << k<<"\n";
    return;
  }
  for(int i = idx ; i < c ; i++){
    if(check[i])continue; 
    Find_Secret_Code(i+1,k+v[i],consonant_cnt+(!Check_Vowel_Or_Consonant(v[i])),vowel_cnt+Check_Vowel_Or_Consonant(v[i]),cnt+1);
  }
}

int main() {
  cin >> l >> c;
  for(int i = 0 ; i  < c ; i++){
    string temp;
    cin>> temp;
    v.push_back(temp);
  }

  sort(v.begin(),v.end());
  Find_Secret_Code(0,"",0,0,0);

}