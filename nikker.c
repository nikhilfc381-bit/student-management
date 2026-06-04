// #include <stdio.h>

// int main() {
//     char str[100], *s, *e, t;
    
//     printf("Enter string: ");
//     scanf("%[^\n]", str);

//     // Find length and move 'e' to the last character
//     for (e = str; *e; e++);
//     int len = e - str; // Pointer subtraction gives length
//     e--; // Step back from null terminator

//     printf("Original: %s\nLength: %d", str, len);

//     // In-place swap using pointers
//     for (s = str; s < e; s++, e--) {
//         t = *s; *s = *e; *e = t;
//     }

//     printf("\nReversed: %s\n", str);
//     return 0;
// }

num = int(input("Enter a number: "))

# Open file in write mode
file = open("multiplication.txt", "w")

for i in range(1, 11):
    result = num * i
    file.write(f"{num} x {i} = {result}\n")

file.close()

print("Multiplication table written into multiplication.txt")