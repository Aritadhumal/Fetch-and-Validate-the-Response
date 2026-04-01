import requests
import pandas as pd

# API endpoint
url = "https://restcountries.com/v3.1/all?fields=name,population,region,area"

try:
    response = requests.get(url)
    print("HTTP Status Code:", response.status_code)

    if response.status_code == 200:
        data = response.json()
        print("Total number of countries retrieved:", len(data))

        countries_list = []

        for country in data:
            common_name = country.get("name", {}).get("common", "N/A")
            population = country.get("population", 0)
            region = country.get("region", "N/A")
            area = country.get("area", 0)

            countries_list.append({
                "common_name": common_name,
                "population": population,
                "region": region,
                "area": area
            })

        # Create DataFrame
        df = pd.DataFrame(countries_list)

        print("\nFirst 10 rows of the dataset:\n")
        print(df.head(10))

    else:
        print("Request failed. Please check the API endpoint.")

except requests.exceptions.RequestException as e:
    print("Error occurred while making the request:", e)