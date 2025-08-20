# src/get_orbit_elements.py

import requests
import matplotlib.pyplot as plt
import numpy as np

def plot_orbit_from_elements(elements, num_points=500):
    # Extract necessary orbital elements
    try:
        a = float(next(e['value'] for e in elements if e['name'] == 'a'))  # semi-major axis in AU
        e = float(next(e['value'] for e in elements if e['name'] == 'e'))  # eccentricity

        # Create an array of angles (true anomaly)
        theta = np.linspace(0, 2 * np.pi, num_points)
        
        # Compute radius for each angle
        r = a * (1 - e**2) / (1 + e * np.cos(theta))

        # Convert polar to Cartesian coordinates
        x = r * np.cos(theta)
        y = r * np.sin(theta)

        # Plot
        plt.figure(figsize=(6, 6))
        plt.plot(x, y, label="Asteroid Orbit")
        plt.plot([0], [0], 'yo', label="Sun")  # Sun at the origin
        plt.title("Asteroid Orbit from Keplerian Elements")
        plt.xlabel("x (AU)")
        plt.ylabel("y (AU)")
        plt.axis("equal")
        plt.grid(True)
        plt.legend()
        plt.show()

    except Exception as ex:
        print("❌ Failed to plot orbit:", str(ex))

def fetch_orbital_elements(asteroid_id):
    print(f"🔭 Fetching orbital elements for asteroid {asteroid_id}...")

    url = f"https://ssd-api.jpl.nasa.gov/sbdb.api?spk={asteroid_id}"

    try:
        response = requests.get(url)
        if response.status_code != 200:
            print(f"❌ Failed to fetch data. Status code: {response.status_code}")
            return None

        data = response.json()
        elements = data.get("orbit", {}).get("elements", None)

        if elements:
            print("✅ Orbital elements fetched successfully.")
            return elements
        else:
            print("⚠️ No orbital elements found in response.")
            return None

    except Exception as e:
        print(f"❌ Exception occurred while fetching orbital elements: {e}")
        return None
