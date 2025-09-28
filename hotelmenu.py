#define the menu
menu = {
    'Pizza':40,
    'Pasta':50,
    'Burger':60,
    'Salad':70,
    'Coffee':30,
} 
#Welcome
print("Welcome to the Resto!")
print("Pizza: Rs40\nPasta: Rs50\nBurger: Rs60\nSalad: Rs70\nCoffee: Rs30")
#take order
order_total = 0
#item 1 includes the first order
item_1 = input("Enter your order: ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"Added {item_1} to your order. Current total: Rs{order_total}")
else:
    print(f"Sorry, {item_1} is not on the menu.")
another_order = input("Do you want to order anything else? (yes/no): ")
if another_order == 'yes':
    item_2 = input("Enter your next order: ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Added {item_2} to your order. Current total: Rs{order_total}")
    else:
        print(f"Sorry, {item_2} is not on the menu.")
print(f"Your final order total is Rs{order_total}. Thank you for dining with us!")
#end of the program        