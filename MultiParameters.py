def order_pizza(size, *toppings, **extras): #** is dictionary, * is a list
    print(f"the size of the pizza is {size}")
    print(f"the pizza has the following toppings")
    for topping in toppings:
        print (topping)
    print(f"the additional details are below:")
    for key,value in extras.items():
        print (f"{key}-{value}")  #for loop for writing a dictionary
if __name__=="__main__":
    order_pizza("medium", "mushroom", "olives", "pepperoni", cold_drink="Pepsi")
    order_pizza("large")
    order_pizza("small", "capsicum", crust_type="thin crust", extra_cheese=True, delivery_time="30 mins")