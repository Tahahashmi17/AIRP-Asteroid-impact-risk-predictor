# src/fetch_jpl_data.py

import requests
import pandas as pd
import os

def fetch_orbital_elements(asteroid_id="2000433"):
    """
    Fetch Keplerian orbital elements for a given asteroid using NASA JPL SBDB API.
    asteroid_id: e.g., '2000433' for Eros
    Returns a dictionary of elements or raises an error.
    """
    url = f"https://ssd-api.jpl.nasa.gov/sbdb.api?sstr={asteroid_id}&orb=1"
    
    print(f"🔭 Fetching orbital elements for asteroid {asteroid_id}...")
    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"Failed to fetch data: {response.status_code}")
    
    data = response.json()
    
    try:
        orb_elements = data['orbital']
        elements = {
            "a": float(orb_elements["a"]),         # Semi-major axis [AU]
            "ecc": float(orb_elements["e"]),        # Eccentricity
            "inc": float(orb_elements["i"]),        # Inclination [deg]
            "raan": float(orb_elements["om"]),      # Longitude of ascending node [deg]
            "argp": float(orb_elements["w"]),       # Argument of periapsis [deg]
            "nu": float(orb_elements["ta"])         # True anomaly [deg]
        }

        print("✅ Orbital elements fetched successfully.")
        return elements

    except KeyError as e:
        raise Exception(f"Missing orbital element in response: {e}")

def fetch_neo_data():
    url = "https://ssd-api.jpl.nasa.gov/cad.api"
    params = {
        "dist-max": "0.05",
        "date-min": "2020-01-01",
        "date-max": "2030-01-01",
        "limit": "1000",
        "sort": "date"
    }

    try:
        print("[*] Sending request to JPL...")
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()

        fields = data.get("fields", [])
        records = data.get("data", [])

        if not records:
            print("[!] No data received from API.")
            return

        df = pd.DataFrame(records, columns=fields)

        # Use absolute path
        base_dir = os.path.dirname(os.path.abspath(__file__))  # src/
        save_path = os.path.join(base_dir, "..", "data", "raw", "neo_data.csv")
        full_save_path = os.path.abspath(save_path)

        print(f"[*] Saving to: {full_save_path}")

        os.makedirs(os.path.dirname(full_save_path), exist_ok=True)
        df.to_csv(full_save_path, index=False)

        print(f"[✓] Saved {len(df)} asteroid records successfully.")

    except Exception as e:
        print(f"[!] Error: {e}")

if __name__ == "__main__":
    fetch_neo_data()
