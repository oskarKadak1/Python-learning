# Lists in lists

# Let's assume that we're able to use the selected numbers to represent any chess piece. We can also assume that every row on the chessboard is a list.
row = []

for i in range(8):
    row.append(WHITE_PAWN)
# It builds a list containing eight elements representing the second row of the chessboard ‒ 
# the one filled with pawns (assume that WHITE_PAWN is a predefined symbol representing a white pawn).

# List comprehensions
# The same effect may be achieved by means of a list comprehension, the special syntax used by Python in order to fill massive lists.
# A list comprehension is actually a list, but created on-the-fly during program execution, and is not described statically.

row = [WHITE_PAWN for i in range(8)]
# The part of the code placed inside the brackets specifies:
# the data to be used to fill the list (WHITE_PAWN)
# the clause specifying how many times the data occurs inside the list (for i in range(8))

# Take a look at some other list comprehension examples:

# Example #1:
squares = [x ** 2 for x in range(10)]
# The snippet produces a ten-element list filled with squares of ten integer numbers starting from zero (0, 1, 4, 9, 16, 25, 36, 49, 64, 81)

# Example #2:
twos = [2 ** i for i in range(8)]
# The snippet creates an eight-element array containing the first eight powers of two (1, 2, 4, 8, 16, 32, 64, 128)

# Example #3:
odds = [x for x in squares if x % 2 != 0 ]
# The snippet makes a list with only the odd elements of the squares list.