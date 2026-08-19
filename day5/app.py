# import requests
# url="https://catfact.ninja/fact"
# response=requests.get(url)
# data=response.json()
# print(data)

# import requests
# url="https://official-joke-api.appspot.com/random_joke"
# response=requests.get(url)
# data=response.json()
# print(data)

import requests
api_key="0c962a94d697c20c6f88c7136f929819"
city=input("Enter the city name: ")
url=f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
response=requests.get(url)
print("Status code:", response.status_code)
data=response.json()
if response.status_code==200:
    print()
    print("weather information")
    print("-------------------")
    print("City:", data['name'])
    print("Temperature:", data['main']['temp'], "c")
    print("Humidity:", data['main']['humidity'], "%")
    print("Weather:", data['weather'][0]['description'])
else:
    print("API Error:", data.get('message'))
