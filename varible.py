# - Single Commnet line
'''
    Multi line Comment

    Variable: Container which store some data.
    Datatypes: Types of Data
        1. primitives (int, float, string, boolean, complex)
        2. collection (List, Tuple, Set, Dictionary)

    input() - take user input
    print() - print message / output function
    type(var_name) - return type of data (datatype)
    id(var_name) - return unique id (Memory Address)

    
'''   
'''
a = input('Enter value of a: ')
name = input('Enater Name: ')
percentage = input("Enter Percetage: ")
Indian = input("Enter indian type (True / False): ")


print("------------- Output --------------")
print(a)
print(name)
print(percentage)
'''
# print("Hello World")
# print("Red and White Skill Education")
# print("I am learning Python Language")

# maths = "Hello"
# print(maths)
# print(type(maths))
# print(id(maths))
'''
    Operator: perform to specific operation
    Arithmatic: + - * / //(floor division) %(modulo) **(power)
    Relational: < <= > >= == !=  ==> True/False
    Assignment: = += -= *= /= //= %= **= (short hand property)
    Logical: and, or, not

    x   y    and         (x or y)
    -------------
    F   F    F
    F   T    F
    T   F    F
    T   T    T

    x   y    or
    -------------
    F   F    F
    F   T    T
    T   F    T
    T   T    T

    Identity: is, is not
    membership: in , not in
    
'''
# a = 15
# b = 15

# print(id(a))
# print(id(b))

# print(a is b)
# print(a not in [11,22,33,44,55])


# print(a + b) # 18
# print(a - b) # 12
# print(a * b) # 45
# print(a / b) # 2.5
# print(a // b) # 2
# print(a % b)  # 3
# print(2 ** 5)
# print(a != b and a < b)

#print(a)
#a = 4 + a
#a += 4
#print(a)

'''
    Type Casting(Type Conversion): convert type into another type
    int(), float(), str(), bool(), list()
'''
'''
a = 100

print(type(a))

b = str(a)    # "100"
print(b)
print(type(b))
'''

a = int(input('Enter a: '))
b = float(input('Enter b: '))

c = a + b
print(c)


























