print("Hello world")
print("I am learning AI")

import requests

# Download a web page
response = requests.get("https://api.github.com")
print(response.status_code)  # Should print 200

first_name = "Dave"
Last_Name ="Abella"

Full_name = first_name + " " + Last_Name

len(Full_name)

is_true = True

age = 16

can_vote = age >=18

age = 25
has_license = True

# AND - both must be true
can_drive = age >= 16 and has_license
print(can_drive)  # True

name = "john"
print (f" hi there my name is {name}")

temperature = 25
if temperature > 25:
    print("It's a hot day")

else:
    print("It's a pleasent day")

has_ticket = True
age = 15

if has_ticket:
    if age < 18:
        print("Enjoy movie")
    else:
        print("Needs supervision")
else: 
    print("Please buy  ticket")

age=15
my_list =["alice",25,age,True, False]

name = print(my_list[0])

Person = {
    "name" : "alice",
    age : 25,
    "city" : "Kannur"     }

Person["name"]= "Dave"
print(Person)
del Person[age]

# Empty set (careful!)
empty_set = set()  # NOT {} - that's a dict!

# Set with values - both ways work
numbers = {1, 2, 3, 4, 5}
fruits = set(["apple", "banana", "orange"])

# From a list (removes duplicates)
scores = [85, 90, 85, 92, 90]
unique_scores = print(set(scores))  # {85, 90, 92}