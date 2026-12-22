# A leap year: writing your own functions

# Your task is to write and test a function which takes one argument (a year) and returns True if the year is a leap year, or False otherwise.
#  The code uses two lists ‒ one with the test data, and the other containing the expected results. The code will tell you if any of your results are invalid.

def is_year_leap(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0

test_data = [1900, 2000, 2016, 1987]
test_results = [False, True, True, False]
for i in range(len(test_data)):
    yr = test_data[i]
    print(yr,"->",end="")
    result = is_year_leap(yr)
    if result == test_results[i]:
        print("OK")
    else:
        print("Failed")
