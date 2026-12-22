# Parameterized functions

# A parameter is actually a variable, but there are two important factors that make parameters different and special:
#   parameters exist only inside functions in which they have been defined, 
# and the only place where the parameter can be defined is a space between a pair of parentheses in the def statement;
#   assigning a value to the parameter is done at the time of the function's invocation, by specifying the corresponding argument.

# def function(parameter):
#    ### 

# Don't forget:
#   parameters live inside functions (this is their natural environment)
#   arguments exist outside functions, and are carriers of values passed to corresponding parameters.
# There is a clear and unambiguous frontier between these two worlds.
# Let's enrich the function above with just one parameter ‒ we're going to use it to show the user the number of a value the function asks for.

# We have to rebuild the def statement ‒ this is what it looks like now:
#  def message(number):
#     ### 
# The definition specifies that our function operates on just one parameter named number. 
# You can use it as an ordinary variable, but only inside the function ‒ it isn't visible anywhere else.

# Let's now improve the function's body:
def message(number):
    print("Enter a number:", number)

# We've made use of the parameter. Note: we haven't assigned the parameter with any value. Is it correct?
# Yes, it is.

# A value for the parameter will arrive from the function's environment.
# Remember: specifying one or more parameters in a function's definition is also a requirement, 
# and you have to fulfil it during invocation. You must provide as many arguments as there are defined parameters.
# Failure to do so will cause an error.

# def message(number):
#     print("Enter a number:", number)

# message()

# outputs an error.
# This looks better, for sure:
def message(number):
    print("Enter a number:", number)

message(1)
# Moreover, it behaves better. The code will produce the following output:
# Enter a number: 1
# The value of the argument used during invocation (1) has been passed into the function, setting the initial value of the parameter named number.

# It's legal, and possible, to have a variable named the same as a function's parameter.
# The snippet illustrates the phenomenon:

def message(number):
    print("Enter a number:", number)

number = 1234
message(1)
print(number)
# A situation like this activates a mechanism called shadowing:
#   parameter x shadows any variable of the same name, but...
#    ... only inside the function defining the parameter.
# The parameter named number is a completely different entity from the variable named number.
# This means that the snippet above will produce the following output:

# Enter a number: 1
# 1234

# A function can have as many parameters as you want, but the more parameters you have, the harder it is to memorize their roles and purposes.
# Let's modify the function ‒ it has two parameters now:
# def message(what, number):
#    print("Enter", what, "number", number)

# This also means that invoking the function will require two arguments.
# The first new parameter is intended to carry the name of the desired value.

# Here it is:
def message(what, number):
    print("Enter", what, "number", number)

message("telephone", 11)
message("price", 5)
message("number", "number")

