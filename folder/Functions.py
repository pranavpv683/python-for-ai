def greet():
    print("hello")

greet()

def greet(name):
    print(f"hello {name}")

greet("john")

def calculate_total(price, tax_rate, discount):
    tax = price * tax_rate
    final_price = price + tax - discount
    print(f"Total: ${final_price}")

# Order matters!
calculate_total(100, 0.08, 10)  # $98

discount = 20

def calculate_total(price): 

    tax_rate = 0.08
    discount = 10
    tax = price * tax_rate
    final_price = price + tax - discount
    print(f"Total: ${final_price}")

calculate_total(100)  
# $98

def add_print(a,b) :
    print(a+b)

add_print(5,6)

def add_return(a,b) :
    return a+b

result = add_return(5,6)
result+10

def calculate_area(width,height):
    area= width*height
    area = area* 1.1
    return area

room_area = calculate_area(10,12)
print (f"Room size : {room_area} sq ft")

def double(number):
    return number * 2

# Store in variable
result = double(5)

# Use in expressions
total = double(5) + double(3)  # 10 + 6 = 16

# Pass to other functions
print(double(10))  # 20

# Use in conditions
if double(7) > 10:
    print("Big number!")

