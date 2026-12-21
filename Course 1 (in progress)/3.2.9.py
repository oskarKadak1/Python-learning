# scenario
# The break statement is used to exit/terminate a loop.
# Design a program that uses a while loop and continuously asks the user to enter a word 
# unless the user enters "chupacabra" as the secret exit word, 
# in which case the message "You've successfully left the loop." should be printed to the screen, 
# and the loop should terminate.

word = input("Enter a word\n")

while word != "chupacabra":
    word = input("Enter a new word\n")
    if word == "chupacabra":
        break
print("You've successfully left the loop")