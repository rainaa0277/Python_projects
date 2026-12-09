import mysql.connector
import time
from datetime import datetime
import sys
import os
from dotenv import load_dotenv
import random

#write a function which will take hostip, user and password
#then python will generate values and keep inserting into mysql

load_dotenv()
SENSORS = ["Sensor-001","Sensor-002","Sensor-003"]


def connect2mysql(db):
    MYSQL_HOST = os.getenv("MYSQL_HOST")
    MYSQL_USER = os.getenv("MYSQL_USER")
    MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")

    make_connection = mysql.connector.connect(host=MYSQL_HOST, 
                                              user=MYSQL_USER, 
                                              password=MYSQL_PASSWORD)
    mycursor = make_connection.cursor()

    print(f"#" * 25 + "Connection to mysql successfully." + "#" * 25)

    mycursor.execute(f"CREATE DATABASE IF NOT EXISTS {db}")
    mycursor.execute(f"USE {db}")

    # 4. Create table
    mycursor.execute(f"""CREATE TABLE IF NOT EXISTS {db} (
        event_id INT AUTO_INCREMENT PRIMARY KEY,
        created_at DATETIME,
        device_id VARCHAR(255),
        temperature_C FLOAT,
        humidity FLOAT,
        status VARCHAR(20)
    )
    """)
    print("Table created successfully.")

    return make_connection, mycursor


def seed_mysql(db,interval):
    make_connection, mycursor = connect2mysql(db)

    print("make_connection",make_connection)
    print("mycursor",mycursor)

    while True:
        
        for device_id in SENSORS:
            created_at = datetime.now()
            status = random.choices(["UP","DOWN"],weights=[90,10], k=1)[0]
            
            if status == "DOWN":
                temperature_C = 0.0
                humidity = 0.0
            else:
                temperature_C = round(random.uniform(-10.0,60.0),2)
                humidity = round(random.uniform(20.0,95.0),2)

            sql_query = f"""
            INSERT INTO {db} 
            (created_at, device_id, temperature_C, humidity, status)
            VALUES (%s, %s, %s, %s,%s)"""

            values = (created_at, device_id, temperature_C, humidity, status)

            mycursor.execute(sql_query, values)
        
        make_connection.commit()

        print(f"Inserted {len(SENSORS)} sensor readings at {datetime.now()}")

        time.sleep(interval)


seed_mysql("IOT",10)




# # 5. Insert values
#     sql_query = f"INSERT INTO {db} (created_at, device_id, temperature_C, 
#     humidity, status) " \
#     "VALUES (%s, %s, %s, %s,%s)"
#     values = ("Rish", "India")

#     mycursor.execute(sql, values)
#     mydb.commit()




# while True:
#     print("1.Setup new connection and create MYSQL DB\n",
#           "2.Drop DB")
#     choose = input("Choose Option 1|2: ")
#     dbname=input("Enter DB name: ").strip()
#     if choose=="1":
#         mydb,mycursor=connect2mysql(dbname)
#     elif choose=="2":
#         print(drop_db(dbname))
#     else:
#         sys.exit()


# print(random.choices(["UP","DOWN"],weights=[50,50], k=1)[0])
