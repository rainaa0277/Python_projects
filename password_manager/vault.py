import sys
import uuid
import logging
import os

os.makedirs("logs",exist_ok=True)

logging.basicConfig(level="DEBUG",filename="logs/vault.log",filemode="a",format="%(asctime)s - %(levelname)s - %(message)s")

vault_details = {}

def add_account():
    
    application_name = input("Enter application name: ")
    username = input("Enter username: ").strip()
    
    if application_name not in vault_details:
        vault_details[application_name] = {}

    else:
        for id,credentials in vault_details[application_name].items():
            if credentials["username"] == username:
                return f"{username} already exists. Try with different username!!"

    
    unique_id = str(uuid.uuid4())
    password = input("Enter password: ").strip()

    vault_details[application_name][unique_id] = {}
    vault_details[application_name][unique_id]["username"] = username
    vault_details[application_name][unique_id]["password"] = password
    
    return f"{application_name} credentials saved for {unique_id}"


if __name__ == "__main__":
    logging.info("Application started")
    while True:
        option = int(input("Choose from the below options\n\n1.Add credentials\n2.View saved credentials\n3.Exit\nChoose option 1|2|3...:").strip())
        logging.debug(f"User selected {option}")
        if option==1:
            done = add_account()
            logging.debug(done)
        elif option==2:
            logging.debug(vault_details)
            print(vault_details)
        elif option==3:
            sys.exit()
        else:
            print("Invalid option")
            continue