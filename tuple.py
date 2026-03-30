# Create a Tuple: Create a tuple named my_tuple containing the numbers 1, 2, 3, 4, and 5.
tuple = (1,2,3,4,5)
print(tuple)

# Access Elements: Access and print the third element of my_tuple.
print(tuple[2])

# Tuple Length: Find and print the length of my_tuple.
lenght_tuple = len(tuple)
print(lenght_tuple)

# Exercise 1: Perform Basic Tuple Operations
a= (1,2,2,2.5,2.6,True, "ABC")
print(a)

# Exercise 2: Tuple Repetition
repeat = a*2
print(repeat)

# Exercise 3: Slicing Tuples
print(a[1:3])

# Exercise 4: Reverse the tuple
print(a[::-1])

# Exercise 5: Access Nested Tuples
w = (1,3,3,4.5,(4, 6, 7),True,"abc")
print(w[4][1]) 

# Exercise 6: Create a tuple with single item 50
g = (50,)
print(g)

# Exercise 7: Unpack the tuple into 4 variables
h = (1,4,70,7)

# Exercise 8: Swap two tuples in Python
t1 = (1,2,3.4,True,"abc")
t2 = (1,4,7,9)
t1,t2 = t2,t1
print(t1)
print(t2)

# Exercise 9: Copy Specific Elements From Tuple
m = t1[2]
print (m)

# Exercise 10: List to Tuple
n = [1,5,8,True, "om"]
o = tuple(n)
print(n)