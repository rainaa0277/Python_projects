from datetime import date, datetime
import csv
import os
import pandas as pd
import sys

CONTACT_BOOK_CSV_PATH = os.path.join(
    os.path.dirname(__file__),
    "data",
    "contact_book.csv"
)
COLUMNS = ["DATE", "NAME", "PHONE_NO", "EMAIL", "CITY"]
############# 0. Menu #############
def menu():
    print()
    print("#"*25+" CONTACT BOOK "+"#"*25)
    print("\n1.Add new contact\n"
      "2.View saved contacts\n"
      "3.Delete a contact\n"
      "4.Search contact by Name\n"
      "5.Search contact by Phone No\n"
      "6.Exit")

    
############# 1. add_contact_info #############
def add_contact_info():
    today=date.today()
    name=input("Enter name: ").strip().lower()

    #keep asking phone num until correct num is received
    while True:
        #ask phone no:
        phone=input("Enter phone no: ").strip()

        #if valid phone no, then break
        if (phone.isdigit() and len(phone)==10):
            break
        #else show invalid message
        print("Phone no must be 10-digit.")
    
    email=input("Enter email: ").strip().lower()
    city=input("Enter city: ").strip().lower()
    
    return today, name, phone, email, city


############# 2. old csv_writer #############
# def csv_writer(contact_info):
#     # COLUMNS = ["DATE","NAME","PHONE_NO","EMAIL","CITY"]

#     if os.path.isfile(CONTACT_BOOK_CSV_PATH):
#         print("file_exists")
#         with open(file=CONTACT_BOOK_CSV_PATH,
#                   mode="a",
#                   newline="",
#                   encoding="utf-8") as file:
#             writer = csv.writer(file)
#             writer.writerow(contact_info) #adds 1 single row
#     else:
#         print("file_doesnot_exists")
#         with open(file=CONTACT_BOOK_CSV_PATH,
#                   mode="w",
#                   newline="",
#                   encoding="utf-8") as file:
#             writer = csv.writer(file)
#             writer.writerows([COLUMNS,contact_info])#adds multiple rows

############# 2. new csv_writer #############
def csv_writer(contact_info):
    df = csv_reader()

    phone = contact_info["phone"].strip()

    if not phone.isdigit() or len(phone) != 10:
        raise ValueError("Phone number must contain 10 digits.")

    if phone in df["PHONE_NO"].astype(str).values:
        raise ValueError("Phone number already exists.")

    new_contact = {
        "DATE": str(date.today()),
        "NAME": contact_info["name"].strip().lower(),
        "PHONE_NO": phone,
        "EMAIL": contact_info["email"].strip().lower(),
        "CITY": contact_info["city"].strip().lower()
    }

    df = pd.concat(
        [df, pd.DataFrame([new_contact])],
        ignore_index=True
    )

    os.makedirs(os.path.dirname(CONTACT_BOOK_CSV_PATH), exist_ok=True)

    df.to_csv(CONTACT_BOOK_CSV_PATH, index=False)

    return df

############# 3. old csv reader #############
# def csv_reader():
#     if not os.path.isfile(CONTACT_BOOK_CSV_PATH):
#         return f"Empty contact book."
#     else:
#         contact_book = pd.read_csv(CONTACT_BOOK_CSV_PATH)
#         return contact_book

############# 3. updated csv reader #############
def csv_reader():
    if not os.path.isfile(CONTACT_BOOK_CSV_PATH):
        return pd.DataFrame(columns=COLUMNS)

    df = pd.read_csv(
        CONTACT_BOOK_CSV_PATH,
        dtype={"PHONE_NO": str}
    )

    # Remove accidental header rows stored as contact records
    df = df[
        df["NAME"].astype(str).str.strip().str.lower() != "name"
    ]

    return df


    
############# 4. old delete contact #############
# def delete_contact():
#     print("#"*25+" DELETING CONTACT "+"#"*25)
#     df = csv_reader()
#     name=input("Name of person: ")
#     phone_no=input("PhoneNo of person: ")

#     clean_df = df[~((df.NAME.str.lower() == name) & (df.PHONE_NO.astype(str) == phone_no))]
#     print(f"\nRemoved contact '{name}' with '{phone_no}'")
#     clean_df.to_csv(CONTACT_BOOK_CSV_PATH,index=False)
    
#     return clean_df

############# 4. new delete contact #############
def delete_contact(name, phone):
    df = csv_reader()

    original_count = len(df)

    df = df[
        ~(
            (df["NAME"].str.lower() == name.strip().lower()) &
            (df["PHONE_NO"].astype(str) == phone.strip())
        )
    ]

    if len(df) == original_count:
        return False

    df.to_csv(CONTACT_BOOK_CSV_PATH, index=False)

    return True



############# 5. old search contact by name #############
# def name_search():
#     print("#"*25+" SEARCHING CONTACT BY NAME "+"#"*25)
#     name2search = input("Enter name to search: ").strip().lower()
#     df = csv_reader()

#     if isinstance(df,str):
#         return df

#     df = df[df.NAME == name2search]

#     if not df.empty:
#         return df
#     else:
#         return f"Name not found."

############# 5. new search contact by name #############
def name_search(name):
    df = csv_reader()

    return df[
        df["NAME"].astype(str).str.strip().str.lower()
        == name.strip().lower()
    ]


############# 5. old search contact by PhoneNo #############
# def number_search():
#     print("#"*25+" SEARCHING CONTACT BY PHONE_NO "+"#"*25)

#     num2search = input("Enter phone_no to search: ").strip()
#     df = csv_reader()

#     if isinstance(df,str):
#         return df
    
#     df = df[df.PHONE_NO.astype(str) == num2search]

#     if not df.empty:
#         return df
#     else:
#         return f"Number not found!!"

    
############# 5.new search contact by PhoneNo #############
def number_search(phone):
    df = csv_reader()

    return df[
        df["PHONE_NO"].astype(str).str.strip()
        == phone.strip()
    ]