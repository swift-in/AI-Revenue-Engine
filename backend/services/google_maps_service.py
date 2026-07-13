from pathlib import Path
import os
import requests
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent.parent

load_dotenv(ROOT_DIR / ".env")

API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

print("GOOGLE MAPS KEY FOUND:", API_KEY is not None)


def search_businesses(query):

    print("Searching:", query)

    url = "https://places.googleapis.com/v1/places:searchText"

    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": API_KEY,
        "X-Goog-FieldMask": "places.displayName,places.formattedAddress,places.rating,places.websiteUri"
    }

    payload = {
        "textQuery": query
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload
    )

    print("STATUS:", response.status_code)

    data = response.json()
    print("DATA:", data)
    for business in data.get("places", []):
     print("BUSINESS:", business)
     return data.get("places", [])