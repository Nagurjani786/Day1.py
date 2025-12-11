# What is Python = A high-level, interpreted programming language known for its readability and versatility.
# Mainly python is a dynamic programming language = Yes, Python is dynamically typed, meaning variable types are determined at runtime.
# Who developed Python = Guido van Rossum
# When was Python developed = Python was first released in 1991.
# Current version of Python = As of 2024, the latest stable version is Python 3.12.
# Why Python is called Python = The name "Python" was inspired by the British comedy series "Monty Python's Flying Circus," which Guido van Rossum enjoyed.
# Features of Python = Easy to learn, extensive libraries, cross-platform compatibility, and support for multiple programming paradigms.
# Uses of Python = Web development, data analysis, artificial intelligence, scientific computing, automation, and more.
# Applications of Python = Used in web applications, data science projects, machine learning models, automation scripts, and network servers.
# Advantages of Python = Simple syntax, large community support, extensive libraries, and versatility across different domains.
# Why use Python = It is beginner-friendly, has a vast ecosystem, and is suitable for a wide range of applications.


 
# what is print function in python = A built-in function used to output text or other data to the console.
# WHAT IS THE USE OF Print function = To display information to the user or for debugging purposes.
print('jani')
print('hello world')
print('welcome to python programming')


# Define Variable = A named location used to store data in memory.
# How to define Variable in python = A variable is a container used to store data in a program so that we can use and change it later.
# Example of defining variable in python = name, age, salary
# Types of variable in python = Local variables, Global variables, Instance variables, Class variables
# Rules for defining variable in python = Variable names must start with a letter or underscore, cannot start with a number, and cannot use reserved keywords.


# What is Local Scope Variable = A variable that is defined within a function and can only be accessed inside that function.
def my_function():
    local_var = "I am a local variable"
    print(local_var)

my_function()

# print(local_var)  # This will raise an error because local_var is not accessible outside the function

# What is Global Scope Variable = A variable that is defined outside of any function and can be accessed from any function within the same module.
global_var = "I am a global variable"
def another_function():
    print(global_var)
another_function()

print(global_var)

# This will work because global_var is accessible everywhere in the module

# python maintain distonary key value pair = Yes, Python has a built-in dictionary data type that stores data in key-value pairs.


# Data Types in Python = int, float, str, list, tuple, dict, set, bool
# Example of Data Types in Python =

int_var = 10               # Integer
print(int_var)
float_var = 10.5          # Float   
print(float_var)
str_var = "Hello"         # String
print(str_var)
list_var = [1, 2, 3]      # List
print(list_var)
tuple_var = (1, 2, 3)     # Tuple
print(tuple_var)
dict_var = {'a': 1, 'b': 2} # Dictionary
print(dict_var)
set_var = {1, 2, 3}      # Set
print(set_var)
bool_var = True           # Boolean
print(bool_var)




# How to check Data Types in Python = Using the type() function
print(type(int_var))
print(type(float_var))  
print(type(str_var))
print(type(list_var))
print(type(tuple_var))
print(type(dict_var))
print(type(set_var))
print(type(bool_var))

# Type Conversion in Python = Converting one data type to another using built-in functions like int(), float(), str(), etc.
# Example of Type Conversion in Python =
num_str = "100"
num_int = int(num_str)  # Converting string to integer
print(type(num_int))
num_float = float(num_int)  # Converting integer to float
print(type(num_float))
str_from_float = str(num_float)  # Converting float to string
print(type(str_from_float))
print(str_from_float)


# Input Function in Python = A built-in function used to take input from the user.
# Example of Input Function in Python =

user_input = input("Enter something: ")
print("You entered:", user_input)
print(type(user_input))  # Input is always of type string


# How to take integer input in python =
int_input = int(input("Enter an integer: "))
print("You entered integer:", int_input)
print(type(int_input))  # Now it's of type integer
# How to take float input in python =
float_input = float(input("Enter a float: "))
print("You entered float:", float_input)
print(type(float_input))  # Now it's of type float
# How to take string input in python =
str_input = input("Enter a string: ")
print("You entered string:", str_input)
print(type(str_input))  # It's of type string
# Comments in Python = Lines in the code that are not executed and are used to explain the code.
# Single-line Comment = Starts with a # symbol      
# This is a single-line comment
print("Hello, World!") 
# This comment explains the print statement

# Multi-line Comment = Enclosed within triple quotes (''' or """)


# This is a multi-line comment
# It can span multiple lines

# Operators in Python = Symbols that perform operations on variables and values.
# Types of Operators in Python = Arithmetic, Assignment, Comparison, Logical, Bitwise, Membership, Identity
# Example of Operators in Python =
a = 10
b = 5


# Arithmetic Operators
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)
print("Floor Division:", a // b)

# Assignment Operators!
c = a   
print("Assignment:", c)
c += b
print("Addition Assignment:", c)
c -= b
print("Subtraction Assignment:", c)
c *= b
print("Multiplication Assignment:", c)
c /= b
print("Division Assignment:", c)
c %= b
print("Modulus Assignment:", c)
c **= b
print("Exponentiation Assignment:", c)
c //= b
print("Floor Division Assignment:", c)


# Comparison Operators
print("Equal:", a == b)
print("Not Equal:", a != b)
print("Greater Than:", a > b)
print("Less Than:", a < b)
print("Greater Than or Equal To:", a >= b)
print("Less Than or Equal To:", a <= b)


# Logical Operators
print("Logical AND:", a > 5 and b < 10)
print("Logical OR:", a > 5 or b > 10)
print("Logical NOT:", not(a > 5))


# Bitwise Operators
print("Bitwise AND:", a & b)
print("Bitwise OR:", a | b)
print("Bitwise XOR:", a ^ b)
print("Bitwise NOT:", ~a)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)


# Membership Operators
my_list = [1, 2, 3, 4, 5]
print("Membership 'in':", 3 in my_list)
print("Membership 'not in':", 6 not in my_list)

# Identity Operators
x = 10
y = 10
print("Identity 'is':", x is y)
print("Identity 'is not':", x is not y)\



# End of Day1.py

print("End of Day 1 Python Basics")



