# The + (plus) sign, when applied to two strings, becomes a concatenation operator:
# string + string
# It simply concatenates (glues) two strings into one. Of course, like its arithmetic sibling, 
# it can be used more than once in one expression, and in such a context it behaves according to left-sided binding.
# In contrast to its arithmetic sibling, the concatenation operator is not commutative, i.e., 
# "ab" + "ba" is not the same as "ba" + "ab".
# Don't forget ‒ if you want the + sign to be a concatenator, not an adder, you must ensure that both its arguments are strings.
fnam = input("May I have your first name, please? ")
lnam = input("May I have your last name, please? ")
print("Thank you.")
print("\nYour name is " + fnam + " " + lnam + ".")

# The * (asterisk) sign, when applied to a string and number 
# (or a number and string, as it remains commutative in this position) becomes a replication operator:
# string * number
# number * string

# For example:
# "James" * 3 gives "JamesJamesJames"
# 3 * "an" gives "ananan"
# 5 * "2" (or "2" * 5) gives "22222" (not 10)

# A number less than or equal to zero produces an empty string.
print("+" + 10 * "-" + "+")
print(("|" + " " * 10 + "|\n") * 5, end="")
print("+" + 10 * "-" + "+")
