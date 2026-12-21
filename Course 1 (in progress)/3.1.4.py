# Equality: the equal to operator (==)
# The == (equal to) operator compares the values of two operands. 
# If they are equal, the result of the comparison is True. If they are not equal, the result of the comparison is False.
# var == 0
# if var is 0, then it will output true
# if var is other than 0, it will output false

var = 0  # Assigning 0 to var
print(var == 0) # Outputs true

var = 1  # Assigning 1 to var
print(var == 0) # Outputs false


# Inequality: the not equal to operator (!=)
# The != (not equal to) operator compares the values of two operands, too. Here is the difference: 
# if they are equal, the result of the comparison is False. If they are not equal, the result of the comparison is True.

var = 0  # Assigning 0 to var
print(var != 0) # Outputs False

var = 1  # Assigning 1 to var
print(var != 0) # Outptus true

# Comparison operators: greater than
# You can also ask a comparison question using the > (greater than) operator.
# If you want to know if there are more black sheep than white ones, you can write it as follows:
# black_sheep > white_sheep  # Greater than
# True confirms it; False denies it.

# Comparison operators: greater than or equal to
# The greater than operator has another special, non-strict variant, 
# but it's denoted differently than in classical arithmetic notation: >= (greater than or equal to).
# There are two subsequent signs, not one.
# Both of these operators (strict and non-strict), as well as the two others discussed in the next section, 
# are binary operators with left-sided binding, and their priority is greater than that shown by == and !=.

# Comparison operators: less than/less than or equal to
# the operators used in this case are: the < (less than) operator and its non-strict sibling: <= (less than or equal to).
# current_velocity_mph < 85  # Less than
# current_velocity_mph <= 85  # Less than or equal to