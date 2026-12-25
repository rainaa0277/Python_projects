import sys
import uuid
import logging
import os
import getpass

os.makedirs("logs",exist_ok=True)

logging.basicConfig(level="DEBUG",filename="logs/vault.log",filemode="a",format="%(asctime)s - %(levelname)s - %(message)s")

vault_details = {}

def add_account():
    application_name = input("Enter application name: ").strip()
    username = input("Enter username: ").strip()

    if application_name not in vault_details:
        vault_details[application_name] = {}
    else:
        for id,credentials in vault_details[application_name].items():
            if credentials["username"] == username:
                print(f"{username} already exists")
                return f"{username} already exists. Try with different username!!"

    unique_id = str(uuid.uuid4())
    password = getpass.getpass("Enter password: ").strip()

    vault_details[application_name][unique_id] = {}
    vault_details[application_name][unique_id]["username"] = username
    vault_details[application_name][unique_id]["password"] = password

    return f"{application_name} credentials saved for {unique_id}"


def view_account():
    if not vault_details:
        print("Vault is empty!!")
        logging.debug("Vault is empty!!")
        return
    
    print("="*20, "PASSWORD VAULT", "="*20)

    for application_name, accounts in vault_details.items():
        print("\nApplication: ",application_name)
        for userid, credentials in accounts.items():            
            print("UserID: ",userid)
            print("Username: ",credentials["username"])
            print("Password: *\n")


def search():
    match_count = 0
    search_username = input("Enter username to search: ").strip()

    for application_name, details in vault_details.items():
        for uid, credentials in details.items():
            if search_username == credentials.get("username"):
                match_count += 1
                logging.info(f"Match Found: {match_count} - UserID: {uid} - Application Name: {application_name}")

    if match_count==0:
        return f"No Matches."
    else:
        return f"{match_count} matches found."


def update():
    if not vault_details:
        logging.info("Empty vault.")
        return
    #1. Program will ask applicatin name
    application_name = input("Enter application name: ").strip()#check if app_name present
    user_count = 0

    #2. Display id and username
    if application_name in vault_details:
        for app_name, detail in vault_details[application_name].items():
            user_count+=1
            logging.info(f"User {user_count} - UserID {app_name} - Username {detail['username']}")
        logging.info("%s User found for app_name %s",user_count, application_name)
    else:
        return f"Application {application_name} not found"

    #3. Ask user what he wants to update - username, pass, both
    update_request = input("Update:\n1.Username\n2.Password\n3.Both\n4.Exit\nChoose from - 1|2|3|4: ").strip()
    
    if update_request == "1":
        userid = input("Insert UserID to update username: ").strip()
        if userid in vault_details[application_name]:
            new_username = input("Enter new username: ").strip()
            vault_details[application_name][userid]["username"] = new_username
            logging.info("Updated vault_details for %s",userid)
        else:
            logging.info("Invalid userid")

    elif update_request == "2":

        userid = input("Insert UserID to update password: ").strip()
        if userid in vault_details[application_name]:
            new_password = getpass.getpass("Enter new password: ").strip()
            vault_details[application_name][userid]["password"] = new_password

            logging.info("Updated password for %s",userid)
        else:
            logging.info("Invalid userid")

    elif update_request == "3":
        userid = input("Insert UserID to update username: ").strip()
        if userid in vault_details[application_name]:
            new_username = input("Enter new username: ").strip()
            new_password = getpass.getpass("Enter new password: ").strip()

            vault_details[application_name][userid]["username"] = new_username
            vault_details[application_name][userid]["password"] = new_password

            logging.info("Updated username and password for %s",userid)
        else:
            logging.info("Invalid userid")

    elif update_request == "4":
        logging.info("Exit Updation.")
        return

    else:
        logging.info("Invalid option.")


def delete():
    #take userid to delete
    application_name = input("Enter application: ").strip()
    userid = input("Enter userid: ").strip()

    if len(vault_details[application_name]) <= 1:
        del vault_details[application_name]

    is_removed = vault_details.get(application_name,{}).pop(userid,"Not Available")
    if is_removed:
        logging.info("userid %s removed from %s ",userid,application_name)
    else:
        return

    
if __name__ == "__main__":
    logging.info("New Session Started######\n")
    while True:
        option = input("\nChoose from the below options\n1.Add credentials\n2.View credentials\n3.Search\n4.Update\n5.Delete\n6.Exit\nChoose options:").strip()
        logging.info("User selected option %s - ",option)
        
        if option=="1":
            done = add_account()
            logging.info(done)
        elif option=="2":
            view_account()
        elif option=="3":
            present = search()
            logging.info(present)
        elif option=="4":
            update()
        elif option=="5":
            delete()
        elif option=="6":
            logging.info("Exiting Out.")
            sys.exit()
        else:
            print("Invalid option")
            continue
