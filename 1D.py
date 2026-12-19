# sum of digits number

num = abs(int(input("Enter the number: ")))
total = 0
while num > 0:
    digit = num % 10
    total = total + digit
    num = num // 10
print("sum of digits =", total)





# num = int(input("Enter the number:"))
# sum = 0
# while num > 0:
#     digit = num % 10
#     sum = sum + digit
#     num = num // 10
# print("sum of digits =", sum)
