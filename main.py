# First of all, take two numbers from the user, store them in variables x and y, respectively.
#  Write a Python program to swap the values present inside x and y and display the results.

a = int(input("Enter a value for a: "))
b = int(input("Enter a value for b: "))

temp = b

b = a
a = temp

print("Value of a after swaping: ", a)
print("Value of b after swaping: ", b)