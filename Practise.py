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


def get_place_info(City, date):
    lat, lon = get_coordinates(City)
    if lat is None or lon is None:
       print(f"Counld not find coordients i guess for{City} :(")
       return None

    url = f"{base_url}?parameters=T2M,PRECTOTCORR,WS2M&community=RE&longitude={lon}&latitude={lat}&start={date}&end={date}&format=JSON"
    weather_response = requests.get(url).json()
    return weather_response

City_input = input("Enter a city pls: ")
Date_Input = "20231015"
data = get_place_info(City_input, Date_Input)

if data:
   weather = data["properties"]["parameter"]

   temp = weather ["T2M"][Date_Input]
   rain = weather ["PRECTOTCORR"][Date_Input]
   wind = weather ["WS2M"][Date_Input]


if temp < 0 or rain < 0 or wind < 0:
 print("that doesnt work my man ")
elif rain < 0.5 and temp > 32 and wind > 5:
   print("DUDE RUN AWAY!!")
elif rain < 1.0 and temp > 27:
   print("dang, you must be brunin there🔥")
elif rain < 2.5 and temp > 20:
   print("Dang you chillin my guy, take a look at your brothers on what they are experincing??")
else:
   print("alr your living the luxery")
   




#print(f"\n --- weather for {City_input} on {Date_Input} --- ")
#print(f"Temperature:  {temp} °C")
#print(f"Precipitation:  {rain} mm/day")
#print(f"Wind Spped:  {wind} m/s")















#City_Input = input("Enter a City:")
#date_input = "20231015"
#data = get_place_info(City_Input, date_input)
#print (data)


#def  get_coordinates(City):
  #  geo_url = "https://maps.googleapis.com/maps/api/geocode/json"
   # params = {"address": City, "key": Google_API_Key}
   
  
   # response = requests.get(geo_url, params=params).json()

  #  if response["status"]== "OK":
   #    location = response["results"][0]["geometry"]["location"]
 #      return location["lat"], location["lng"]
  #  else:
   #     return None, None

#def get_place_info(City, date):
  #  lat, lon = get_coordinates(City)

  #  if lat is None or lon is None:
  #      print(f"Could not find the coordinates i guess for){City}" ":( ")
  #      return None

  #  url = f"{base_url}?parameters=T2M,PRECTOTCORR,WS2M&community=RE&longitude={lon}&latitude={lat}&start={date}&end={date}&format=JSON" 
  #  weather_response = requests.get(url).json()
  #  return weather_response