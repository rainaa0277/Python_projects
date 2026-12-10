import mysql.connector
import time
from datetime import datetime
import sys
import os
from dotenv import load_dotenv
import random


load_dotenv()

SENSORS = ["Sensor-001","Sensor-002","Sensor-003"]

def connect2mysql(db,table):
    MYSQL_HOST = os.getenv("MYSQL_HOST")
    MYSQL_USER = os.getenv("MYSQL_USER")
    MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")

    make_connection = mysql.connector.connect(host=MYSQL_HOST, 
                                              user=MYSQL_USER, 
                                              password=MYSQL_PASSWORD)
    mycursor = make_connection.cursor()

    print("\nConnection successfull.\n")

    mycursor.execute(f"CREATE DATABASE IF NOT EXISTS {db}")
    mycursor.execute(f"USE {db}")

    # 4. Create table
    mycursor.execute(f"""CREATE TABLE IF NOT EXISTS {table} (
        event_id INT AUTO_INCREMENT PRIMARY KEY,
        created_at DATETIME,
        device_id VARCHAR(255),
        temperature_C FLOAT,
        humidity FLOAT,
        status VARCHAR(20)
    )
    """)

    return make_connection, mycursor



def seed_mysql(db,table,interval):
    make_connection, mycursor = connect2mysql(db,table)

    try:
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
    
    except KeyboardInterrupt:
        print("\nSensor simulation stopped")

    finally: 
        mycursor.close()
        make_connection.close()
        print("MYSQL connection closed gracefully.")


# Look STATUS column
# if status is DOWN, add HEALTHY AND DOWN SENSORS
# Refresh if in the next poll, sensor is up
def check_sensor_health(db,table):
    
    make_connection, mycursor = connect2mysql(db,table)
    try:
        while True:
    #get the most recent row for each sensor
            query = f"""
            SELECT device_id,
            MAX(created_at) AS last_seen
            FROM {table} 
            WHERE status = 'DOWN'
            group by device_id"""
            
            mycursor.execute(query)

            recent_log = mycursor.fetchall()

            for each_sensor in recent_log:
                print(each_sensor)
            time.sleep(5)

    except KeyboardInterrupt:
        print("Keyboard exit.")

    finally:
        mycursor.close()
        make_connection.close()
        print("MYSQL connection closed gracefully.")



check_sensor_health("sensor_data","sensor_data")
