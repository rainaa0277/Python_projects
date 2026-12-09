from utility import *

#show menu:
while True:
    menu()
    option = input("Choose option 1|2|3...").strip()
    
    if option == "1": #Add new contact
        contact_info = add_contact_info()
        #insert contact to csv
        csv_writer(contact_info)
    
    elif option=="2":
        #read the csv and display the names
        view_df = csv_reader()
        print(view_df)

    elif option=="3":
        view_cleaned_df = delete_contact() #delete contact
        print(view_cleaned_df)

    elif option=="4":
        search_by_name=name_search()
        print(search_by_name)

    elif option=="5":
        search_by_number = number_search()
        print(search_by_number)

    elif option=="6":
        print("Book closed.")
        sys.exit()
        
    else:
        print("Invalid option!! Choose again.")

    
    








#ask user which CRUD operation he wants to perfrom 

