#include <stdio.h>
#include <string.h> // functions that allow us to work with strings "in a nice way"
#include <ctype.h>

int main(void){
    // strings in C are actually character arrays, where the last character is called a null terminator
    // that signifies the end of the string
    // char a[5];
    // a[0] = 't';
    // a[1] = 'e';
    // a[2] = 's';
    // a[3] = 't';
    // a[4] = '\0'; // the null terminator! will not be printed

    // printf("%s\n", a);

    // char test[5] = "test";
    // printf("%s\n", test);

    // for (int i = 0; i < 5;i++)
    //     printf("test[%d]='%c'\n", i, test[i]); // have no reference, assuming digit, character formatters
    


    // char test2[] = "Some big long string!"; // dont know the length? thats ok
    // printf("test2: %s\n", test2);

    char mystring[] = "Some string!!!";
    int length = strlen(mystring); // from string.h, will give me length of string NOT including null terminator
    printf("String's length: %d\n", length);

    int count_s = 0;

    for (int i = 0; i < length; i++)
        // if (tolower(mystring[i]) == 's') count_s++; - using ctype.h, cheating!
        if (mystring[i] == 's' || mystring[i] == 'S') count_s++;


    printf("S count: %d\n", count_s);

    char s1[] = "My string to copy!";
    char s2[50];

    strcpy(s2, s1);

    printf("s2: %s\n", s2);

    int test = 12;
    printf("test: %d\n", test);

    return 0;
}

// summary. strings in c are just character arrays with null terminators at the end, can be printed through
// printf with %s. can be manipulated and iterated through with for loops and [index].. copied, etc