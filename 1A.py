# write a program to check whether the input number is odd or even

number = int(input("Enter Your Number: "))
if number % 2 == 0:
    print(str(number) + " is an Even Number")
else:
    print(f"{number} is an Odd Number")
