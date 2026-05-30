import requests
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")

def get_data(place,days = None):
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}"
    response = requests.get(url)
    content = response.json()
    filtered_data = content["list"]
    filtered_data = filtered_data[:8*days]
   
    return filtered_data    
if __name__ == "__main__":
    print(get_data("Noida",2))
