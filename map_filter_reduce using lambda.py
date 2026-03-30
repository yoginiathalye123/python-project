# Write a Python program to sort a list of tuples using Lambda.
a=[4,8,7,56,9]
c=sorted(a,key=lambda x:x)
print(c)

# Write a Python program to square and cube every number in a given list of integers using Lambda
b = [1,6,45,7,56]
square = list(map (lambda x:x**2,b))
cube = list(map (lambda x:x**3,b))
print(square,cube)

# Write a Python program to count the even and odd numbers in a given array of integers using Lambda.
even_no= list(filter(lambda x:x%2==0,b))
print(even_no)
odd_no= list(filter(lambda x:x%2 !=0,b))
print(odd_no)

# Write a Python program to add two given lists using map and lambda.
e=[1,6,5]
f=[2,6,3]

add_lists = list(map(lambda x,y:x+y,e,f))
print(add_lists)