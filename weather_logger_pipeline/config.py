import os
from dotenv import load_dotenv
import requests
import json
import time

load_dotenv()

MYSQL_HOST = os.getenv("MYSQL_HOST")
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

#first get data from meteo api
OPEN_METEO_WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

#chd: 30.74° N, 76.79° E
#mumbai 19.076090° N, 72.877426° E
#manali 32.2396° N latitude and 77.1887° E longitude
#delhi 28.6448° N, 77.2167° E

#city name: latitude, longitude
CITY = {
    	"Chandigarh": (30.74, 76.79), 
    	"Mumbai": (19.076090, 72.877426), 
    	"Manali": (32.2396, 77.1887), 
    	"Delhi": (28.6448, 77.2167),
        "Bangalore": (12.9716, 77.5946)
    }


file = os.getcwd()
print(file)


while True:
	try:
		for city,coordinates in CITY.items():
			lat = coordinates[0]
			long = coordinates[1]
			
			temp_param = {"latitude": lat,"longitude": long,"current": "temperature_2m"}
			rh_param = {"latitude": lat, "longitude": long, "current": "relative_humidity_2m"}

			temp_response = requests.get(OPEN_METEO_WEATHER_URL, params=temp_param, timeout=10).json()
			rh_response = requests.get(OPEN_METEO_WEATHER_URL, params=rh_param, timeout=10).json()
			print("###",city,"###")
			timestamp = temp_response.get("current").get("time")
			temp_json = temp_response.get("current").get("temperature_2m")
			rh_json = rh_response.get("current").get("relative_humidity_2m")

			print(timestamp)
			print(temp_json)
			print(rh_json)
	except requests.exceptions.RequestException as err:
		print("Something wrong",err)
	time.sleep(120)


	







# responses_temp = requests.get(OPEN_METEO_WEATHER_URL, params = temp_params)
# responses_humid = requests.get(OPEN_METEO_WEATHER_URL, params = humid_params)
# print(responses_temp.json())
# print()
# print(responses_humid.json())



# create a function which will take state_name and call config.
# config will fetch its lat,long and call responses_humid, responses_temp

# def get_params(city):
# 	city = city.title()
	
# 	my_dict = {}
# 	entities = ["temperature_2m","relative_humidity_2m"]
    
# 	if city in CITY:
# 		lat, long = CITY.get(city)
        
# 		my_dict["lat"]=lat
# 		my_dict["long"]=long
# 		my_dict["current"]=
# 	print(my_dict)
# 	return my_dict

# get_params("chandigarh")


#I want i should get data for temp and humidity everytime for each city