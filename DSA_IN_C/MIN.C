#include <stdio.h>

int main()
{
    int arr[10] = {23, 45, 6, 12, 4, 1};

    int min = arr[0];

    for (int i = 1; i < 6; i++)
    {
        if (min > arr[i])
        {
            min = arr[i];
        }
    }

    printf("Minimum element = %d\n", min);

    return 0;
}