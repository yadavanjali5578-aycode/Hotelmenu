#define the meanu of restaurant
menu = {
    'pizza':40,
    'pasta':50,
    'salad':60,
    'coffee':30,
    'burgur':70,
}
#greet
print("Welcome to python restaurant")
print("pizza': Rs40\npasta: Rs50\nsalad: Rs60\ncoffee: Rs30\nburgur: Rs70")

order_total = 0
#70+60=130

item_1 = input("Enter the name of item you want to order =")
if item_1 in menu:
    order_total += menu[item_1] # 0 + 50
    print(f"please ordet something else we can serve you")
else:
    print("orderd item {item_1} is not available yet!")

another_order = input("Do you want to add anothe item? (Yes/No)")
if another_order == "Yes":
    item_2 = input("Enter the name of second item = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Item {item_2} has been added to order")
    else:
        print(f"orderd irem {item_2} is not available!")

print(f"The total amount of item to pay is {order_total}")
