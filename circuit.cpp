#include<iostream>
#include<vector>
#include<algorithm>

using namespace std;

int main(){
    int t;
    cin >> t;

    while(t--){
        int n;
        cin >>n;
        vector<int>switches(2*n);
        int count_ones=0;
        for (int i = 0; i<2 *n; ++i){
            cin >> switches[i];
            if(switches[i]==1) count_ones++;


        }
        int max_lights_on = min(count_ones,n);
        int min_lights_on = count_ones % 2;

        cout << min_lights_on<<""<<max_lights_on<<endl;

    }
}
return 0;
