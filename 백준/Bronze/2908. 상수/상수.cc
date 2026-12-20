#include <iostream>
#include <string>
using namespace std;

string a;
string b;
string temp;
string temp2;
int main()
{
    cin >> a >> b;
    for(int i = 0 ; i < a.length();i++ )
    {
        temp += a[a.length()-1-i];
    }
      for(int i = 0 ; i < b.length();i++ )
    {
        temp2 += (b[b.length()-1-i]);
    }
    if(stoi(temp) > stoi(temp2))
    {
        cout << temp;
    }
    else{
        cout << temp2;
    }
    
}