# Positional parameter passing

# A technique which assigns the i'th (first, second, and so on) argument to the i'th (first, second, and so on) 
# function parameter is called positional parameter passing, while arguments passed in this way are named positional arguments.
# You've used it already, but Python can offer a lot more. 

def my_function(a, b, c):
    print(a, b, c)

my_function(1, 2, 3)

# Note: positional parameter passing is intuitively used by people in many social occasions. 
# For example, it may be generally accepted that when we introduce ourselves we mention our first name(s) before our last name, e.g., "My name's John Doe."
# Incidentally, Hungarians do it in reverse order.

# Let's implement that social custom in Python. The following function will be responsible for introducing somebody:
def introduction(first_name, last_name):
    print("Hello, my name is", first_name, last_name)

introduction("Luke", "Skywalker")
introduction("Jesse", "Quick")
introduction("Clark", "Kent")
print("------------------")
# Now imagine that the same function is being used in Hungary. In this case, the code would look like this:

def introduction(first_name, last_name):
    print("Hello, my name is", first_name, last_name)

introduction("Skywalker", "Luke")
introduction("Quick", "Jesse")
introduction("Kent", "Clark")

