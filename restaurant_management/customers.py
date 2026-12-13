import os
from datetime import datetime
import csv

file = "customer_backup.csv"

def is_customer_registered():

    phone_number = input("Enter phone number: ") #get phone no. only

    if not os.path.exists(file):
        name = input("Enter name: ")
        with open(file,mode="w",newline="",encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["PHONE_NUMBER","CUSTOMER_NAME"])
            w.writerow([phone_number,name])
        return f"Registered"
    
    else: #File exists
        with open(file,mode="a+",newline="",encoding="utf-8") as f:
            f.seek(0)
            r = csv.DictReader(f)

            phone_number_exists = any(row.get("PHONE_NUMBER",False) == phone_number for row in r)
            customer_name_exists = next((row for row in r if row.get("PHONE_NUMBER") == phone_number),None)

            if phone_number_exists and customer_name_exists is not None:
                print(f"{customer_name_exists['CUSTOMER_NAME'].title()}: Phone Number: {phone_number}.")
                return f"Existing customer"
            else:
                name = input("Enter name: ")
                w = csv.writer(f)
                w.writerow([phone_number,name])
                return f"Registered"

