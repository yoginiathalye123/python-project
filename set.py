#Exercise 1: Perform Basic Set Operations
a={1,2,2,26,True,True,False,"Shruti","Shruti"}
print(a)

#add value or append
a.add("yash")
print(a)

#remove the value
a.remove("Shruti")
print(a)

#discard
a.discard(26)
print(a)


# Exercise 2: Union of Setss
a= {1,2,3,4,5,6}
b={5,6,7,8,9,10}

#c = a.union(b) # union of a and b
c = a|b
print(f"set b:{a}")
print(f"set b:{b}")
print(f"set b:{c}")

#Exercise 3: Intersection of Sets
d = a & b
print(d)

#Exercise 4: Difference of Sets
e = a-b
print(e)

#Exercise 5: Symmetric Difference
f = a^b
print(f)
g = a.symmetric_difference(b)
print(g)

#Exercise 6: Add a list of Elements to a Set
set1= {55,6,7, 8,9}
set1.update(a)
print(a)

#Exercise 7: Set Difference Update - will give which is unique of set a not in set b
a.difference_update(b)
print(a)

#Exercise 8: Remove Items From Set Simultaneously
z={1,1,1,2,2,2,2,3,3,3,5,5,5}
z.difference_update({1,4,5})
print(z) # only unique items and mentioned are removed 

#Exercise 9: Check Subset
main_set = {1,2,3,4,5,6}
sub_set ={3,6,7}
y = sub_set.issubset(main_set)
print(y)# False
x= {2,3,5}
w= x.issubset(main_set)
print(w)# True


#Exercise 10: Check Superset"""
k = main_set.issuperset(sub_set)
print(k)# False
s = main_set.issuperset(x)
print(s)# True