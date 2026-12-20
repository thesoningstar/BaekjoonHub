
#include <iostream>
#include<vector>
#include<algorithm>

using namespace std;
const int MAX = 10003;

bool Cut_node[MAX];
int discovered[MAX];
vector<int>graph[MAX];
int number;

int dfs(int node,bool isRoot){
    discovered[node] = ++number;
    int ret = discovered[node];
    int child = 0;
    
    for(auto i: graph[node]){
        int next = i;
        if(discovered[next]){
            ret = min(ret , discovered[next]);continue;
        }
        child++;
        int prev = dfs(next,false);
        
        if(!isRoot && prev >= discovered[node])Cut_node[node] = true;
        ret = min(ret,prev);
    }
    if(isRoot&&child>=2)Cut_node[node]=true;
    
    return ret;
    
}



int main(int argc, const char * argv[]) {
    // insert code here...
    int V, E;
    cin >> V >> E;
    for(int i = 0 ; i < E ; i ++){
        int From, to;
        cin >> From >> to;
        graph[From].push_back(to);
        graph[to].push_back(From);
    }
    for(int i = 1 ; i <= V; i++){
        if(!discovered[i]){
            dfs(i,true);
        }
    }
    int cnt=0;
    for(int i = 1 ; i <= V ; i++){
        cnt+=Cut_node[i];
    }
    cout << cnt <<"\n";
    for(int i = 1; i <= V ; i++){
        if(Cut_node[i])cout << i<<" ";
    }
    
}
