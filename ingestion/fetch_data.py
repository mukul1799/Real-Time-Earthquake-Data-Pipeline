import requests
import pandas as pd
from datetime import datetime

# USGS Earthquake API (past 30 days)
URL = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_month.geojson"


def fetch_earthquake_data():
    """
    Fetch earthquake data from USGS API
    """
    response = requests.get(URL)
    
    if response.status_code != 200:
        raise Exception("Failed to fetch data from USGS API")

    data = response.json()

    records = []

    for feature in data["features"]:
        props = feature["properties"]
        coords = feature["geometry"]["coordinates"]

        records.append({
            "time": datetime.utcfromtimestamp(props["time"] / 1000),
            "magnitude": props["mag"],
            "place": props["place"],
            "longitude": coords[0],
            "latitude": coords[1],
            "depth": coords[2],
            "event_id": feature["id"]
        })

    df = pd.DataFrame(records)

    return df


if __name__ == "__main__":
    df = fetch_earthquake_data()
    print(df.head())
    print(f"\nTotal records: {len(df)}")