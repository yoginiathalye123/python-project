# A dictionary is like a collection of key-value pairs. each value is associated with a unique key. you can use the key to access the value.

person = {"name":"Alice","age":25,"City":"Jaipur"}
print(person["name"])

#Dictionary comprehension: similar to list comprehension, but it creates a dictionary

names = ["Alice","Bob","Charlie"]
ages = [25,30,35]
age_dict = {name:age for name, age in zip(names,ages)}
print(age_dict)

#Add New Key-Value Pair: Add a new key-value pair, 'profession': 'Doctor', to the dictionary and print the updated dictionary
person["Gender"]="Male"
print(person)

#Modify Value: Change the value of the age key to 40 in the dictionary and print the updated dictionary
person["age"]=40
print(person)

#Access Key: Print the value associated with the city key.
print(person["City"])

#Exercise 1: Remove Key-Value Pair : Remove the profession key-value pair from the dictionary.
del person["age"]
print(person)

#Get Items (Key-Value Pairs): Print all key-value pairs (items) in the dictionary.
if "Name" in person:
    print("It is present")
else:
    print("It is not present")

#Clear Dictionary
i={"name":"shubham","age": 32}
# i.clear()
# print(i)

#Merge two Python dictionaries into one
b={"city":"Jaipur", "state": "Rajasthan"}
c={*i,*b}
print(c)

#Count Character Frequencies

#Access Nested Dictionary
sampleDict = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}
print(sampleDict["class"]["student"]["marks"])

#Print the value of key ‘history’ from nested dictonary
print(sampleDict["class"]["student"]["marks"]["physics"])

#Initialize dictionary with default values
employees = ['Kelly', 'Emma']
defaults = {"designation": 'Developer', "salary": 8000}
a=dict.fromkeys(employees,defaults)
print(a)