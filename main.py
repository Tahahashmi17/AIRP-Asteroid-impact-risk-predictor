# main.py

from src.fetch_jpl_data import fetch_neo_data
from src.clean_data import clean_neo_data
from src.orbit_prediction import simulate_asteroid_orbit
from src.get_orbit_elements import fetch_orbital_elements, plot_orbit_from_elements
from src.orbit_prediction import simulate_orbit_with_elements
from src.impact_risk import compute_impact_risk

if __name__ == "__main__":
    print("🚀 Step 1: Fetching JPL NEO Data")
    fetch_neo_data()

    print("\n🧹 Step 2: Cleaning and Converting Data")
    clean_neo_data()

    print("\n🪐 Step 3: Orbit Prediction with Physics Model")
    #simulate_asteroid_orbit()  # Optional physics-based simulation

    print("\n🌌 Step 4: Real Orbit Prediction Using NASA Keplerian Elements")
    try:
        # Example: Eros (Asteroid ID 433 or 2000433)
        elements = fetch_orbital_elements("2099942")
        print("[DEBUG] Fetched orbital elements:", type(elements), elements)

        # ✅ Plot the orbit using fetched elements
        print("\n📈 Step 5: Plotting the Orbit from Elements")
        plot_orbit_from_elements(elements)

        print("\n☄️ Step 6: Estimating Impact Risk")
        risk_events = compute_impact_risk(elements, num_days=730, threshold_au=0.005)
        if risk_events:
            print(f"⚠️ {len(risk_events)} potential close approaches found:")
            for date, dist in risk_events:
                print(f"   • Date: {date}, Distance: {dist:.6f} AU")
        else:
            print("✅ No significant close approaches within simulated period.")

    except Exception as e:
        print("❌ Failed during orbital element processing or impact risk analysis:", str(e))

    print("\n✅ All steps completed successfully.")
