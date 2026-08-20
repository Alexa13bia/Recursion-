#include<stdio.h>
int main(){
    int arr[8]={23,123,45,272,67,82,432,23};
    int max = arr[0];
    for (int i =1; i < 8;i++){
        if(arr[i] > max){
            max =arr[i];
        }
    }
    printf("max element in array is :  %d\t",max);




    return 0;

}