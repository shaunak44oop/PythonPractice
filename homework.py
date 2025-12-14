def order_pizza(size, *toppings, **options):
    base_prices = {"small": 8, "medium": 10, "large": 12} #key=size, value=price
    #initialising price for extra items
    topping = 1.50
    cheesestuff_extra = 2.00
    cheese_extra = 1.00
    delivery_extra = 3.00
    #finding base price through pizza size
    subtotal = base_prices.get(size, 0)
    #total price of toppings (price of one topping x number of toppings)
    subtotal += len(toppings) * topping

    if options.get("crust") == "cheese_stuffed" : #("crust") is the key, "cheese_stuffed" is the value
        subtotal += cheesestuff_extra #if key-value matches, add the price to subtotal
    if options.get("cheese_extra") : #("cheese_extra") is the key, value is true if it exists
        subtotal += cheese_extra #if key-value matches, add the price to subtotal
    if options.get("delivery") : ##("delivery") is the key, value is true if it exists
        subtotal += delivery_extra #if key-value matches, add the price to subtotal

    discount = 0 #initialising discount=0 since discount isn't compulsory
    if options.get("coupon") == "SAVE10": #checks if ("coupon") key has a ("SAVE10") value
        discount = 0.1 * subtotal #if it does match, initialise a 10% discount
    new_total = subtotal - discount #then subtract discount from subtotal to get final total

    print(f"Pizza size: {size}") #printing pizza size
    if toppings: #if toppings list contains some items
        print("Toppings: ") #title
        for i in toppings: #for loop to go through each item
            print(f" - {i}") #printing each item
    else:
        print("No toppings") #if no toppings are selected

    if options: #if options dictionary contains some key-value pairs
        print("Options: ") #title
        for key, value in options.items(): #for loop to go through each k/v pair in the dictionary
            print(f"{key} = {value}") #printing each k/v pair to show the user

    print("-------------------------------------------------------") #seperator

    print(f"Subtotal: ${subtotal}") #printing subtotal
    print(f"Discount: ${discount}") #printing discount
    print(f"Total: ${new_total}") #printing new total
    print("Order placed! Enjoy 🍕") #thank you msg

# order_pizza("large", "pepperoni", "olive", "basil", crust="cheese_stuffed", delivery=True, cheese_extra=True, coupon="SAVE10")
# order_pizza("small", "chicken", "prawns", cheese_extra=True)