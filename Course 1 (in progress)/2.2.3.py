# floats, are numbers that have (or may have) a fractional part after the decimal point
# ex. 2.5 or -0.4
#They can also be written as .4 (meaning 0.4) and 4. (meaning 4.0)
print(4.)
print(.4)

# 4 is an integer number, whereas 4.0 is a floating-point number.
# The point is what makes a float.
# it's not only points that make a float. You can also use the letter e.
# 3E8 or 3e8 is the same thing. Meaning 3 x 10^8 or 300000000
print(3e8)
print(3E8)

# When you run this literal through Python:
print(0.0000000000000000000001) 
# this is the result:
# 1e-22
# Python always chooses the more economical form of the number's presentation,
# and you should take this into consideration when creating literals.