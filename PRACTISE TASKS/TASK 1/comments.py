



# This is a single line comment. 

n = input("Enter a number: ")  # We can use single like comment to explain the code.


'''
This is a multi-line comment.
It can comment out multiple lines.
'''

"""
This is also a multi-line comment.
It can also comment out multiple lines.
"""

n = input("Enter a number: ")  
if n.isdigit():  # Check if the input is a digit
    n = int(n)  # Convert the input to an integer
    '''
    This codde first checks if user entered a digit or not.
    If user entered a digit, it converts the input to an integer.
    This code is checking if the number is positive, negative, or zero.
    '''
    if n > 0:
        print("Positive number")
    elif n < 0:
        print("Negative number")
    else:
        print("Zero")