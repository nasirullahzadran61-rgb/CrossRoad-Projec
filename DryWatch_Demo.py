import requests
import pyodide_http
pyodide_http.patch_all()
from pyscript import document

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







def run_weather(event):
      event.preventDefault()
      City_input = document.querySelector("#fname").value
      output_box = document.querySelector("#output")

      

      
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

            output_box.innerText = (f"---- Last 30 days average: {temp}°C, {rain} mm/day of rain, {wind} m/s of wind ----\n")


            if temp == -999 or rain < 0 or wind < 0:
                  output_box.innerText +=("Invalid input, Please try again.")
            elif rain < 0.3 and temp > 33 and wind > 5:
                  output_box.innerText +=("🔴 Warning!, We have detected Severe heat + high wind evaporating, Please seek shelter and try staying in safe cool areas.  ")
            elif rain < 0.8  and temp > 28:
                  output_box.innerText +=("🟠Danger!, Dangerous dryness and heat stress, Please take shelter in a safe and cool area.")
            elif rain < 2.5 and temp > 20:
                  output_box.innerText +=("🟡 Caution, Low rainfall starting to dry out soil")
            elif temp <= 20 and rain < 0.5:
                  output_box.innerText += ("⚪ Cold drought, Bone-dry air and soil even without summer heat")
            elif temp < 0:
                  output_box.innerText +=("❄️ Below 0, Sub-zero temperatures; precipitation locked as snow/ice")
            elif rain < 2.5 and wind > 6.5:
                  output_box.innerText +=("🟠 Risky, High winds stripping moisture faster than light rain replaces it")
            elif rain > 8.0:
                  output_box.innerText +=("🔵 there is heavy rainfall")
            elif temp < 12 and rain >= 2.5:
                  output_box.innerText +=("⚪ Cool, wet weather with healthy moisture reserves ")
            else:
                  output_box.innerText +=("🟢 Comfortable temperatures (12°C-28°C) with steady rainfall (>= 2.0 mm/day) and calm winds")
#🟠🟡🟢🔵🟣🔴     