# BASIC OPERATORS
# An operator is a symbol of the programming language, which is able to operate on the values.
# For example, just as in arithmetic,
# the + (plus) sign is the operator which is able to add two numbers, giving the result of the addition.

# Available operators include:
# +
# -
# *
# /
# //
# %
# ** 

print(2 ** 3)
print(2 ** 3.)
print(2. ** 3)
print(2. ** 3.)
print("------------")
# when both ** arguments are integers, the result is an integer, too;
# when at least one ** argument is a float, the result is a float, too.

# MULTIPLICATION
# An * (asterisk) sign is a multiplication operator.
print("MULTIPLICATION")
print(2 * 3)
print(2 * 3.)
print(2. * 3)
print(2. * 3.)
print("--------------")

# DIVISION
# A / (slash) sign is a division operator.
# The value in front of the slash is a dividend, the value behind the slash, a divisor.
print("DIVISION")
print(6 / 3)
print(6 / 3.)
print(6. / 3)
print(6. / 3.)
print("--------------")
# The result produced by the division operator is always a float,
# regardless of whether or not the result seems to be a float at first glance: 1 / 2,
# or if it looks like a pure integer: 2 / 1.

# INTEGER DIVISION
# A // (double slash) sign is an integer division operator. It differs from the standard / operator in two details:
# its result lacks the fractional part ‒ it's absent (for integers), or is always equal to zero (for floats);
# this means that the results are always rounded;
# it conforms to the integer vs. float rule.
print("INTEGER DIVISION")
print(6 // 3)
print(6 // 3.)
print(6. // 3)
print(6. // 3.)
# As you can see, integer by integer division gives an integer result. All other cases produce floats.
print(6 // 4)
print(6. // 4)
print(-6 // 4)
print(6. // -4)
print("-----------------")
# The result is two negative twos. The real (not rounded) result is -1.5 in both cases.
# However, the results are the subjects of rounding. 
# The rounding goes toward the lesser integer value, and the lesser integer value is -2, hence: -2 and -2.0.

# REMAINDER (MODULO)
# Its graphical representation in Python is the % (percent) sign
# The result of the operator is a remainder left after the integer division.
# In other words, it's the value left over after dividing one value by another to produce an integer quotient.
print("REMAINDER (modulo)")
print(14 % 4)
# As you can see, the result is two. This is why:
# 14 // 4 gives 3 → this is the integer quotient;
# 3 * 4 gives 12 → as a result of quotient and divisor multiplication;
# 14 - 12 gives 2 → this is the remainder.
print(12 % 4.5)
print("-------------------")
# 3.0 – not 3 but 3.0. The rule still works:
# 12 // 4.5 gives 2.0,
# 2.0 * 4.5 gives 9.0,
# 12 - 9.0 gives 3.0. 
# HOW NOT TO DIVIDE
# division by zero doesn't work.
# Do NOT try to:
# perform a division by zero;
# perform an integer division by zero;
# find a remainder of a division by zero.

# ADDITION
# The addition operator is the + (plus) sign, which is fully in line with mathematical standards.
print("ADDITION")
print(-4 + 4)
print(-4. + 8)
print("-----------")

# The subtraction operator, unary and binary operators
# The subtraction operator is obviously the - (minus) sign, 
# although you should note that this operator also has another meaning ‒ it can change the sign of a number.
# In subtracting applications, the minus operator expects two arguments:
# the left (a minuend in arithmetical terms) and right (a subtrahend).
# For this reason, the subtraction operator is considered to be one of the binary operators,
# just like the addition, multiplication and division operators.
print("SUBTRACTION")
print(-4 - 4)
print(4. - 8)
print(-1.1)
print("----------")

# By the way: there is also a unary + operator. You can use it like this:
print("EXTRA")
print(+2)
# The operator preserves the sign of its only argument – the right one.
# Although such a construction is syntactically correct, 
# using it doesn't make much sense, and it would be hard to find a good rationale for doing so.