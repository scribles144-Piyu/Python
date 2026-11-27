#include<stdio.h>
int main()
{
    int i,j,k;
    for(i = 1;i<=4;i++)
    {
        for(k = 1;k<i;k++)
        {
            if(i==1)
            {
                break;
            }
            printf(" ");
        }

        for(j = 1;j<=9-2*i;j++)
        {
            printf("*");
        }
        
        printf("\n");
    }
    return 0;
}