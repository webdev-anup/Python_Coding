#  number of terms in the fibonacci series

fibonacci = int(input("Enter the number of terms:"))
a = 0
b = 1
#display the heading
print("Fibonacci Series:")
for i in range(fibonacci):
    print(a)
    c = a + b
    a = b
    b = c

