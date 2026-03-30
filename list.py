#A list is like collection of items
# you can store multiple items
# items can be accessed by any position(index)
# list is very flexible and allow you to change,add,remove value

# Exercise 1: Perform Basic List Operations
# list = [12,23,12,3.4,"yogini",True]
# print(list)

# #ACCESS ELEMENT
# print(list[1])

# # Length of list
# print(len(list))

# # Add element
# list.append(12)

# # Remove element
# list.remove(3.4)

# print(list)

# Exercise 2: Perform List Manipulation
# numbers = [5, 2, 9, 1, 7]

# # Insert element
# numbers.insert(2, 6)

# # Sort list
# numbers.sort()

# # Reverse list
# numbers.reverse()

# Slice list
# print(numbers[1:3])
# print(numbers)


## Exercise 3: Sum and average of all numbers in a list
# numb = [5, 2, 9, 1, 7,2,2]
# sum = sum(numb)
# len = len(numb)
# avg = sum%len
# print(avg)

# # Exercise 4: Reverse a list
# numb.reverse()
# print(numb)

# # Exercise 5: Turn every item of a list into its square
# square = [i**2 for i in range (5)]
# print(square)

# # Exercise 6: Find Maximum and Minimum
# print(max(numb))
# print(min(numb))

# # Exercise 7: Count Occurrences
# print(numb.count(2))

# # Exercise 8: Sort a list of numbers
# y = [1,5,3,89,65]
# y.sort()
# print(y)

# # Exercise 9: Create a copy of a list
# y = [1,5,3,89,65]
# z=y
# print(z)
# #or
# copy = y.copy()
# print(copy)

# Exercise 10: Combine two lists
# list1= [1.4,6,8,5,0,"yuhy"]
# list2= ["thgt",True]
# combined_list = list1+list2
# print(combined_list)

# # Access Elements: Print the third element.
# s=[1,4,5.6,89]
# print(s[2])

# # List Length: Print the number of elements in the list
# print(len(s))

# # Check if Empty: Write a code to check is list empty.
# e=len(s)
# if e == 0:
#     print("list is empty")
# else:
#     print("list is filled")


# # Change Element: Change the second element of a list to 200 and print the updated list.
# s[1] = 200
# print(s)

# # Append Element: Add 600 o the end of a list and print the new list.
# s.append(600)
# print(s)

# # Insert Element: Insert 300 at the third position (index 2) of a list and print the result.
# s.insert(3, 300)
# print(s)

# # Remove Element (by value): Remove 600 from the list and print the list.
# s.remove(600)
# print(s)

# # Remove Element (by index): Remove the element at index 0 from the list print the list.
# s.pop(1)
# print(s)