#include<stdio.h>

int fibo(int n) {
    if(n<=1){
        return n ;
    }
    return fibo(n-1) + fibo(n-2);
}

int main(){
    int num ;
    printf("enter number : ");
    scanf("%d" , &num);
    int result = fibo(num);
    printf("Fibonacci number = %d", result);

    return 0;

}