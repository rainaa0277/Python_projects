import menu
import customers

while True:
    menu.display_menu()
    # customers.is_customer_registered()
    #check for registered customer before making order. Thats better.
    menu.choose_order()
    try_again = input("Wanna order again? ")
    if try_again =="y":
        continue
    break
