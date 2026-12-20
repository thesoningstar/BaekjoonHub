#include <iostream>
#include <string>
#include <cmath>

bool isPalindrome(int n){
    auto s = std::to_string(n);
    for(int i = 0; i <= s.size() / 2; i++){
        if(s[i] != s[s.size() - 1 - i]){
            return false;
        }
    }
    return true;
}

bool isPrime(int n){
    if(n == 1){
        return false;
    }else{
        int dividers = 0;
        int limit = std::sqrt(n);
        for(int i = 2; i <= limit; i++){
            if(n % i == 0){
                return false;
            }
        }
    }
    return true;
}

int main(){
        
    int n;
    std::cin >> n;
    
    while(true){
        if(isPalindrome(n) && isPrime(n)){
            std::cout << n;
            break;
        }
        n++;
    }
    
    return 0;
    
}