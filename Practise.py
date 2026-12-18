import requests

base_url = "https://power.larc.nasa.gov/api/temporal/daily/point"

def get_coordinates(City):
   geo_url = "https://nominatim.openstreetmap.org/search"
   params = {"q": City, "format": "json", "limit": 1}

   headers = {"User-Agent": "CrossRoadWeatherProject/1.0"}

   response = requests.get(geo_url, params=params, headers=headers).json()

   if len(response) > 0:
      lat = float(response[0]["lat"])
      lon = float(response[0]["lon"])
      return lat, lon
   else:
      return None, None


def get_place_info(City, start_date, end_date):
    lat, lon = get_coordinates(City)
    if lat is None or lon is None:
       print(f"Counld not find coordients for { City} i guess  :(")
       return None

    url = f"{base_url}?parameters=T2M,PRECTOTCORR,WS2M&community=RE&longitude={lon}&latitude={lat}&start={start_date}&end={end_date}&format=JSON"
    weather_response = requests.get(url).json()
    return weather_response
def get_average(data_dict):
   clean_value = []
   for value in data_dict.values():
      if value != -999:
         clean_value.append(value)
   if len(clean_value) == 0:
            return -999
   return round(sum(clean_value) / len (clean_value), 2)







while True:
 City_input = input("Enter a city pls: ")
 if City_input.lower() == "quit":
  break

 
 start_input = "20231001"
 end_input = "20231030"
 data = get_place_info(City_input, start_input, end_input )

 if data:
   weather = data["properties"]["parameter"]

   temp_dict = weather ["T2M"]
   rain_dict = weather ["PRECTOTCORR"]
   wind_dict = weather ["WS2M"]

   temp = get_average(temp_dict)
   rain = get_average(rain_dict) 
   wind = get_average(wind_dict)

   print(f"---- Last 30 days average: {temp}°C, {rain} mm/day of rain, {wind} m/s of wind ----")


   if temp == -999 or rain < 0 or wind < 0:
      print("that doesnt work my man ")
   elif rain < 0.5 and temp > 32 and wind > 5:
         print("DUDE RUN AWAY!!")
   elif rain < 1.0 and temp > 27:
         print("dang, you must be brunin there🔥")
   elif rain < 2.5 and temp > 20:
         print("Dang you chillin my guy, take a look at your brothers on what they are experincing??")
   elif temp <= 20 and rain < 0.5:
         print("Cold drought")
   elif temp < 0:
         print("thats chilly")
   elif rain < 2.0 and wind > 6.0:
         print("super strong winds!, possibly a drought?")
   elif rain > 8.0:
         print("there is heavy rainfall")
   else:
      print("alr your living the luxery")
