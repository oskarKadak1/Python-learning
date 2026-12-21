c0 = int(input("Enter a non-negative and non-zero integer number\n"))
steps = 0

while c0 != 1:
    if c0 % 2 == 0:
        c0 = c0 / 2
        print(c0)
        steps = steps + 1
    elif c0 % 2 != 0:
        c0 = 3 * c0 + 1
        print(c0)
        steps = steps + 1
print("steps =", steps)