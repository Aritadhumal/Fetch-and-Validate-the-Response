import requests

url = "https://restcountries.com/v3.1/all?fields=name,population,region,area"

try:
    response = requests.get(url)
    print("HTTP Status Code:", response.status_code)

    if response.status_code == 200:
        data = response.json()
        print("Total number of countries retrieved:", len(data))
    else:
        print("Request failed. Please check the API endpoint.")

except requests.exceptions.RequestException as e:
    print("Error occurred while making the request:", e)