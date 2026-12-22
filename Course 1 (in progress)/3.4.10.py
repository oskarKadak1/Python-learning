# Question: how can you swap the values of two variables?
variable_1 = 1
variable_2 = 2

variable_2 = variable_1
variable_1 = variable_2

# If you do something like this, you would lose the value previously stored in variable_2. 
# Changing the order of the assignments will not help. You need a third variable that serves as an auxiliary storage.

# This is how you can do it:

variable_1 = 1
variable_2 = 2

auxiliary = variable_1
variable_1 = variable_2
variable_2 = auxiliary

# Python offers a more convenient way of doing the swap:
variable_1 = 1
variable_2 = 2

variable_1, variable_2 = variable_2, variable_1

# Now you can easily swap the list's elements to reverse their order:
my_list = [10, 1, 8, 3, 5]

my_list[0], my_list[4] = my_list[4], my_list[0]
my_list[1], my_list[3] = my_list[3], my_list[1]

print(my_list)

# output: [5, 3, 8, 1, 10]
# However, this won't be acceptable with a list containing 100+ elements,
# So we can use the for loop to do the same thing automatically.

print("--------------------------------------")
length = len(my_list)

for i in range(length // 2):
    my_list[i], my_list[length - i - 1] = my_list[length - i - 1], my_list[i]
 
print(my_list) 

# we've assigned the length variable with the current list's length 
# we've launched the for loop to run through its body length // 2 times 
# (this works well for lists with both even and odd lengths, because when the list contains an odd number of elements, 
# the middle one remains untouched)
# we've swapped the i element (from the beginning of the list) with the one with an index equal to (length - i - 1) 
# (from the end of the list); in our example, for i equal to 0 the (length - i - 1) gives 4; for i equal to 1, it gives 3 ‒ this is exactly what we needed.

