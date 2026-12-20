# SCENARIO
# Your task is to complete the code in order to evaluate the following expression:
# 3^3 - 2x^2 + 3x - 1
# The result should be assigned to y.
# Remember that classical algebraic notation likes to omit the multiplication operator
# ‒ you need to use it explicitly. Note how we change data type to make sure that x is of type float.
# Keep your code clean and readable, and test it using the data we've provided, 
# each time assigning it to the x variable (by hardcoding it). 
# Don't be discouraged by any initial failures. Be persistent and inquisitive.

# SAMPLE INPUT
#  x = 0
# x = 1
# x = -1 

# SAMPLE OUTPUT
# y = -1.0
# y = 3.0
# y = -9.0

x =  0
x = float(x)
y = 3*x**3-2*x**2+3*x-1
print("y =", y)

x =  1
x = float(x)
y = 3*x**3-2*x**2+3*x-1
print("y =", y)

x =  -1
x = float(x)
y = 3*x**3-2*x**2+3*x-1
print("y =", y)
