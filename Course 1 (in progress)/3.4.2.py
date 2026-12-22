numbers = [10, 5, 7, 2, 1] # the list
print("Original list contents:", numbers)  # Printing original list contents.

numbers[0] = 111 # changes the first element in the list
print("\nPrevious list contents:", numbers)  # Printing previous list contents.

numbers[1] = numbers[4]  # Copying value of the fifth element to the second.
print("New list contents:", numbers)  # Printing current list contents.