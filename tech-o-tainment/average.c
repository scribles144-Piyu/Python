#include <stdio.h>
int main() {
    int i, sum = 0, count = 0;
    printf("For exiting enter 999 \n");
    while (1) {
        scanf("%d", &i);
        if (i == 999) {
            break;
        }
        sum += i;
        count++;
    }
    if (count > 0) {
        int avg = sum / count;
        printf("Average: %d\n", avg);
    } else {
        printf("No numbers entered.\n");
    }
    return 0;
}