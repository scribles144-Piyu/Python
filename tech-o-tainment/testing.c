#include<stdio.h>
int main()
{
    int x = 7;
    int y = x++ + ++x;
    printf("%d",x++ + ++x);
}