#include <stdio.h>

int arr[] = {-100, -89, -56, -5, 0, 6, 10, 75, 99};
int n = 9;

// Linear Search
int linearSearch(int key, int *comp) {
    *comp = 0;
    for (int i = 0; i < n; i++) {
        (*comp)++;
        if (arr[i] == key)
            return i;
    }
    return -1;
}

// Binary Search
int binarySearch(int key, int *comp) {
    int low = 0, high = n - 1;
    *comp = 0;

    while (low <= high) {
        int mid = (low + high) / 2;
        (*comp)++;

        if (arr[mid] == key)
            return mid;
        else if (arr[mid] < key)
            low = mid + 1;
        else
            high = mid - 1;
    }
    return -1;
}

int main() {
    int key;
    int compL, compB;
    int resL, resB;

    printf("Array: ");
    for (int i = 0; i < n; i++)
        printf("%d ", arr[i]);

    printf("\n\nEnter element to search: ");
    scanf("%d", &key);

    resL = linearSearch(key, &compL);
    resB = binarySearch(key, &compB);

    printf("\n--- Results ---\n");

    printf("Linear Search -> Comparisons: %d, %s\n",
           compL, (resL != -1) ? "Found" : "Not Found");

    printf("Binary Search -> Comparisons: %d, %s\n",
           compB, (resB != -1) ? "Found" : "Not Found");

    return 0;
}