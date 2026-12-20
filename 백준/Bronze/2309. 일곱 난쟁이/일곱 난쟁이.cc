//
//  main.cpp
//  beakjoon
//
//  Created by 손현준 on 2021/01/13.
//
#include <iostream>
#include <algorithm>
using namespace std;

int small_man[9];
int tall;
int ckeck;
void s_print(int a , int b)
{
    for(int i = 0 ; i < 9 ; i++)
    {
        if(i == a || i == b )
        {
            continue;
        }
        cout << small_man[i] << endl;
    }
}
void sol()
{
    sort(small_man,small_man+9);
    for (int i = 0 ; i < 9; i++) {
        tall+=small_man[i];
    }
    ckeck = tall - 100;
    
    for(int i = 0 ; i < 8 ; i ++)
    {
        for (int j =  i+1; j < 9 ; j++)
        {
         
                if(small_man[i] + small_man[j] == ckeck)
                {
                    s_print(i,j);
                    return;
                }
        }
            
    }
}

int main() {
    for (int i = 0 ; i< 9; i++) {
        cin >> small_man[i];
    }
 
    sol();
    
}
