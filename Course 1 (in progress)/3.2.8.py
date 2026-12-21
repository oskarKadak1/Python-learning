# break – exits the loop immediately, and unconditionally ends the loop's operation; 
#   the program begins to execute the nearest instruction after the loop's body;
# continue – behaves as if the program has suddenly reached the end of the body; 
#   the next turn is started and the condition expression is tested immediately.

print("break - example")

print("The break instruction:")
for i in range(1, 6):
    if i == 3:
        break
    print("Inside the loop.", i)
print("Outside the loop.")

print("---------------------------")
print("continue - example")

print("\nThe continue instruction:")
for i in range(1, 6):
    if i == 3:
        continue
    print("Inside the loop.", i)
print("Outside the loop.")

print("---------------------------")
print("More examples")

largest_number = -99999999
counter = 0

while True:
    number = int(input("Enter a number or type -1 to end the program: "))
    if number == -1:
        break
    counter += 1
    if number > largest_number:
        largest_number = number

if counter != 0:
    print("The largest number is", largest_number)
else:
    print("You haven't entered any number.")

print("--------------------------")
largest_number = -99999999
counter = 0

number = int(input("Enter a number or type -1 to end program: "))

while number != -1:
    if number == -1:
        continue
    counter += 1

    if number > largest_number:
        largest_number = number
    number = int(input("Enter a number or type -1 to end the program: "))

if counter:
    print("The largest number is", largest_number)
else:
    print("You haven't entered any number.")

# Look carefully, the user enters the first number before the program enters the while loop. 
# The subsequent number is entered when the program is already in the loop.