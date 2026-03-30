#WAP to create a calculator by defining function 
def calculator (a,b,c):
    print("a:",a,"+","b:",b, "+","c:",c,"=", a+b+c)
    print("a:",a,"","b:",b, "","c:",c,"=" ,a*b*c)
    print("a:",a,"-","b:",b, "-","c:",c,"=" ,a-b-c)
    print("a:",a,"/","b:",b, "/","c:",c,"=" ,a/b/c)

calculator(1,2,3)

# 1. Write a Python function to find the maximum of three numbers.
def max_no(d,e,f):
    max = d
    if e> max:
        max = e
    if f> max:
        max = f
    print(max)

max_no(7,4,6)


# 2. Write a Python function to sum all the numbers in a list.
def sum_no(d,e,f):
    print(d+e+f)
sum_no(1,2,3)


# 3. Write a Python function to multiply all the numbers in a list.
def mul_no(d,e,f):
    print(d*e*f)
mul_no(1,2,3)


# 4. Write a Python function to calculate the factorial of a number (a non-negative integer).
#  The function accepts the number as an argument.




# 5. Write a Python program to print the even numbers from a given list.
def print_even_numbers(lst):
    for num in lst:
        if num % 2 == 0:
            print(num, end=" ")

print_even_numbers([12, 7, 9, 4, 18, 5])