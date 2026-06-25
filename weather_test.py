import requests

Api_key = "28370cd334184637b1390937261406"
city = input("enter city")
url = f"http://api.weatherapi.com/v1/current.json?key={Api_key}&q={city}"
response = requests.get(url)
data = response.json()
print(data)
