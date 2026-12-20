# armstrong number check

num = int(input("Enter a Number: "))
temp = num
total = 0
digits = len(str(num))

while temp > 0:
    digit = temp % 10
    total += digit ** digits
    temp //= 10

if total == num:
    print(num, "is an Armstrong number.")
else:
    print(num, "is not an Armstrong number.")

# Python function ro check the armstrong number

def is_armstrong(num):
    digits = str(num)
    power = len(digits)
    total = 0
    for i in digits:
        total += int(i) ** power
    return total == num
n = int(input("Enter a number:"))
if is_armstrong(n):
    print(n, "is an armstrong number")
else:
    print(n, "is not an armstrong number")
