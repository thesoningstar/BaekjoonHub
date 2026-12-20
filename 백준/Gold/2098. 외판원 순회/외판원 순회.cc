#include <iostream>


#include <algorithm>



using namespace std;




int d[1<<20][30];


int a[30][30];


int n ;



int main(void){


    cin >> n;


    d[1][0] = 0;


    for (int i = 0 ; i < n; i ++){


        for(int j = 0 ;j < n ; j++){


            cin >> a[i][j];


        }


    }


    for (int i=0; i<(1<<n); i++) {


        for (int j=0; j<n; j++) {


            d[i][j] = 100000000;


        }


    }


    d[1][0] = 0;


    for(int i = 0 ; i <(1<<n); i++){


        for (int j = 0; j < n ; j++){


            if(i & (1 << j)){


                for(int k = 0 ; k < n ; k++){


                    if(k != j && !(i&(1<<k)) && a[j][k]){


                        d[i|(1<<k)][k] = min(d[i|(1<<k)][k],d[i][j]+a[j][k]);


                        


                    }


                }


            }


        }


    }


    int ans = 1000000000;


    for(int i = 1; i < n ; i++){


        if(a[i][0]){


            ans = min(ans, d[(1<<n)-1][i]+a[i][0]);


        }


    }


    cout << ans;


}


