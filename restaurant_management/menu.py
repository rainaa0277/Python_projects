import customers
import time

menu = {
            "101": {"item":"burger", "category":"fastfood", "price":120, "available":True},
            "102": {"item":"shake", "category":"beverage", "price":150, "available":True},
            "103": {"item":"sandwich", "category":"snacks", "price":110, "available":True},
            "104": {"item":"pizza", "category":"fastfood", "price":250, "available":True},
            "105": {"item":"coke", "category":"beverage", "price":50, "available":False},
            "106": {"item":"coffee", "category":"beverage", "price":80, "available":True}
        }

def display_menu():
    print("\n" + "#"*18 + "\tFOOD HUB TODAYS MENU\t" + "#"*18)
    print(f'\n{"ID":<18}{"ITEM":<18}{"CATEGORY":<18}{"PRICE":<18}')
    for id, value in menu.items():   
        if value.get("available")==True:
            print(f"{id:<18}{value['item']:<18}{value['category']:<18}{value['price']:<18}")


def choose_order():
    print("\n1. Order\n2. Exit\n")
    
    choose = input("Press 1 to Order and 2 to Exit: ").strip()

    if choose == "1":
        is_registered = customers.is_customer_registered()
        print(is_registered)

        available_item_code = [k for k,v in menu.items() if v["available"]==True]
        price_of_ordered_items = []
        
        while True:
            item_code = input("Choose 'ID' to order: ").strip()
            if item_code not in available_item_code:
                print("Please choose 'ID' from menu!!.")
                continue
            quantity = int(input("Select quantity: ").strip())
            price2pay = int(menu[item_code].get('price')) * quantity
            price_of_ordered_items.append(price2pay)
            choose_again = input("Anything else you want to order? Y|N: ").lower().strip()
            if choose_again in ("y","yes"):
                continue
            else:
                break
        
        print("Total Bill",sum(price_of_ordered_items))

        time.sleep(2)
        print("Payment received. Thankyou.")
        print("We are processing your order")
    
    elif choose =="2":
        print("Thankyou for visiting.")
        return False
    
    return True
