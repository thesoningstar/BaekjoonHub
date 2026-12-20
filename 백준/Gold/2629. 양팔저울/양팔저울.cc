#include <iostream>

using namespace std;
int n,n2; 
int chu[40];
int cheak[40][40005];

void Cheak_w(int i , int w)
{
  if(i > n || cheak[i][w])
  {
    return;
  }
    cheak[i][w] = 1;
    Cheak_w(i+1,abs(w -chu[i]));
    Cheak_w(i+1,w +chu[i]);
    Cheak_w(i+1,w);
}

int k;
int main()
{
    cin >> n ;
    for(int i = 0; i < n; i ++)
    {
        cin >> chu[i];
    }
    Cheak_w(0,0);
    cin >> n2 ;

    for(int i = 0 ; i < n2 ; i++)
    {
      cin >> k;

      if(cheak[n][k])
      {
        cout<<"Y ";
      }
      else
      {
        cout<<"N ";
      }
    }
}