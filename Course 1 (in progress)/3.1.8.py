number1 = int(input("Enter first number\n"))
number2 = int(input("Enter second number\n"))
number3 = int(input("Enter third number\n"))

LargestNumber = number1

if number2 > LargestNumber:
    LargestNumber = number2

if number3 > LargestNumber:
    LargestNumber = number3

print("The largest number is:", LargestNumber)