# Operators and their priorities
print(2+3*5)
# Python follows the hierarchy of priorities, where multiplication and division come before addition and subtraction

# Operators and their bindings
# The binding of the operator determines
# the order of computations performed by some operators with equal priority, 
# put side by side in one expression.
# Most of Python's operators have left-sided binding, 
# which means that the calculation of the expression is conducted from left to right.
print(9 % 6 % 2)
# There are two possible ways of evaluating this expression:
# from left to right: first 9 % 6 gives 3, and then 3 % 2 gives 1;
# from right to left: first 6 % 2 gives 0, and then 9 % 0 causes a fatal error.
# The result should be 1. This operator has left-sided binding. But there's one exception.
print(2 ** 2 ** 3)
# The two possible results are:
# 2 ** 2 → 4; 4 ** 3 → 64
# 2 ** 3 → 8; 2 ** 8 → 256
# The result clearly shows that the exponentiation operator uses right-sided binding.
print(-3 ** 2)
print(-2 ** 3)
print(-(3 ** 2))

# List of Priorities

# Priority | Operator     |
# 1        | **           |
# 2        | +, -         | unary
# 3        | *, /, //, %  |
# 4        |+, -          | binary

print(2 * 3 % 5)
# Both operators (* and %) have the same priority,
# so the result can be guessed only when you know the binding direction.

# Operators and parentheses
# you're always allowed to use parentheses, which can change the natural order of a calculation.
# In accordance with the arithmetic rules, subexpressions in parentheses are always calculated first.
# In accordance with the arithmetic rules, subexpressions in parentheses are always calculated first.
# You can use as many parentheses as you need, and they're often used to improve the readability of an expression,
# even if they don't change the order of the operations.
# for example:
print((5 * ((25 % 13) + 100) / (2 * 13)) // 2)

print((2 ** 4), (2 * 4.), (2 * 4)) 

print((-2 / 4), (2 / 4), (2 // 4), (-2 // 4))

print((2 % -4), (2 % 4), (2 ** 3 ** 2))

