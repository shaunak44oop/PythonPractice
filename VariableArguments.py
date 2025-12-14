print("If entering only 1 or 2 variables, declare the rest of them as 0")

def addition (a,b,c=0): #optional parameter
    return a+b+c

result = addition(5,6, 10)
print(result)

def addition_var (*args): #* number of arguments (variable argument)
    total = 0
    for x in args:
        total+=x
    return total

result1 = addition_var(1,2,3,46,8,9)
print(result1)

def addition_var_2 (**kwargs): #keyword based argument
    for key,value in kwargs.items():
        print(key,value)


addition_var_2(x=5, y=10, z=6)

