import requests
import pandas as pd

# API endpoint
url = "https://restcountries.com/v3.1/all?fields=name,population,region,area"

try:
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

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

        # -------- Task 3 --------

        # Region with highest total population
        region_population = df.groupby("region")["population"].sum()
        highest_population_region = region_population.idxmax()

        # Country with largest area
        largest_country = df.loc[df["area"].idxmax(), "common_name"]

        print("Region with the highest total population:", highest_population_region)
        print("Country with the largest area:", largest_country)

    else:
        print("Request failed with status code:", response.status_code)

except requests.exceptions.RequestException as e:
    print("Error occurred while making the request:", e)