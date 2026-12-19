import os
import pandas as pd
from sqlalchemy import create_engine, text
import logging
from dotenv import load_dotenv
import requests
import json
import time
import sys


#configure logger
logging.basicConfig(level=logging.DEBUG, 
                    filename="weather.log",
					format="%(asctime)s - %(levelname)s - %(message)s")

load_dotenv()

MYSQL_HOST = os.getenv("MYSQL_HOST")
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_PORT = os.getenv("PORT")
MYSQL_DB = os.getenv("DB_NAME")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


server_engine = create_engine(f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}")

with server_engine.begin() as conn:
	conn.execute(text(f"CREATE DATABASE IF NOT EXISTS `{MYSQL_DB}`"))

db_engine = create_engine(f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}")



#first get data from meteo api
OPEN_METEO_WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

#city name: latitude, longitude
CITY = {
    	"Chandigarh": (30.74, 76.79), 
    	"Mumbai": (19.076090, 72.877426), 
    	"Manali": (32.2396, 77.1887), 
    	"Delhi": (28.6448, 77.2167),
        "Bangalore": (12.9716, 77.5946)
    }


## HELPER FUNCTION
def get_temperature_status(input_temp):
	if input_temp is None:
		return "Unknown"
	elif float(input_temp) < 5:
		return "Freezing"
	elif float(input_temp) >= 5 and float(input_temp) < 15 :
		return "Cold"
	else:
		return "Hot"

def get_humidity_status(input_humidity):
	if input_humidity is None:
		return "Unknown"
	elif input_humidity < 30:
		return "Dry"
	elif input_humidity >=30 and input_humidity <= 60:
		return "Normal"
	elif input_humidity >60 and input_humidity <= 80:
		return "Humid"
	else:
		return "Very Humid"


#I need these columns for my pandas dataframe
COLUMNS = ["observation_time", 
			"city", 
			"latitude", 
			"longitude", 
			"temperature_C", 
			"humidity_%", 
			"temperature_status", 
			"humidity_status"]

rows = []

while True:
	try:
		for city,coordinates in CITY.items():
			lat = coordinates[0]
			long = coordinates[1]

			
			param = {"latitude": lat, "longitude": long, "current": ["temperature_2m","relative_humidity_2m"]}
			
			response = requests.get(OPEN_METEO_WEATHER_URL, params=param, timeout=10).json()

			current = response.get("current",{})
			timestamp = current.get("time")
			temp_json = current.get("temperature_2m")
			rh_json = current.get("relative_humidity_2m")


			# data is coming
			# now use pandas to clean the incoming data and transform
			# then push the data to mysql
			rows.append({"observation_time":timestamp,
			             "city": city,
						 "latitude": lat,
						 "longitude": long,
						 "temperature_C": temp_json,
						 "humidity_%": rh_json,
						 "temperature_status": get_temperature_status(temp_json),
						 "humidity_status":get_humidity_status(rh_json)})

		df = pd.DataFrame(rows,columns=COLUMNS)
		print(df)
		logging.debug("df:----> %s",df)
		

		# here we will insert the records into mysql
		df.to_sql(name="weather_data_2026",con=db_engine,if_exists="append",index=False)

		#clear the rows list after inserting into mysql so that fresh rows are inserted always into mysql
		rows.clear()
		# print("After clearning rows:\n",rows)

		##############################################

		#wait for 20sec before the next fetch
		time.sleep(900)
	
	except requests.exceptions.RequestException as err:
		logging.debug("Something wrong: ", err)
	
	except KeyboardInterrupt:
		logging.debug("Keyboard Interrupt. Exiting Program!!")
		sys.exit()
	

#now I have to generate an excel report
#And integrate LLM







