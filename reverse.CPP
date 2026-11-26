#include<iostream>
#include<algorithm>
#include<vector>
using namespace std;

int reverse(vector<int> arr){
    reverse(arr.begin(),arr.end());

    for(int i = 0; i<n; i++){cout<<arr[i]<<endl;}
    return 0;
}


int main(){
    vector<int> arr ={1,2,3,4,5,6};
    
    reverse(arr);

    return 0;
    


}