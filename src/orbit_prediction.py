# src/orbit_prediction.py

from astropy import units as u
from astropy.time import Time
from poliastro.bodies import Sun
from poliastro.twobody import Orbit
from poliastro.plotting.static import StaticOrbitPlotter
import matplotlib.pyplot as plt

def plot_orbit_from_elements(elements, asteroid_name="Asteroid"):
    print("📈 Plotting real orbit from Keplerian elements...")

    # Extract required parameters
    def get_val(name):
        for el in elements:
            if el['name'] == name:
                return float(el['value'])
        return None

    a = get_val('a')               # semi-major axis (au)
    e = get_val('e')               # eccentricity
    i = np.radians(get_val('i'))   # inclination (radians)
    w = np.radians(get_val('w'))   # argument of periapsis (ω)
    om = np.radians(get_val('om')) # longitude of ascending node (Ω)

    if None in [a, e, i, w, om]:
        print("⚠️ Missing orbital elements. Cannot plot.")
        return

    # Parametrize the orbit
    theta = np.linspace(0, 2 * np.pi, 500)
    r = (a * (1 - e**2)) / (1 + e * np.cos(theta))

    # Convert to Cartesian coordinates in orbital plane
    x_orb = r * np.cos(theta)
    y_orb = r * np.sin(theta)
    z_orb = np.zeros_like(x_orb)

    # Rotation matrices
    Rz_om = np.array([
        [np.cos(om), -np.sin(om), 0],
        [np.sin(om),  np.cos(om), 0],
        [0,           0,          1]
    ])
    Rx_i = np.array([
        [1, 0,           0],
        [0, np.cos(i),  -np.sin(i)],
        [0, np.sin(i),   np.cos(i)]
    ])
    Rz_w = np.array([
        [np.cos(w), -np.sin(w), 0],
        [np.sin(w),  np.cos(w), 0],
        [0,          0,         1]
    ])

    # Combined rotation
    R = Rz_om @ Rx_i @ Rz_w

    # Apply rotation
    coords = np.dot(R, np.array([x_orb, y_orb, z_orb]))

    # Plot
    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection='3d')
    ax.plot(coords[0], coords[1], coords[2], label=asteroid_name)
    ax.scatter(0, 0, 0, color='yellow', label='Sun', s=100)

    ax.set_title(f"Orbit of {asteroid_name}")
    ax.set_xlabel("X (AU)")
    ax.set_ylabel("Y (AU)")
    ax.set_zlabel("Z (AU)")
    ax.legend()
    ax.grid(True)
    plt.tight_layout()
    plt.show()

def simulate_orbit_with_elements(element_dict):
    print("🧠 Simulating orbit from real orbital elements...")

    orbit = Orbit.from_classical(
        Sun,
        a=element_dict["a"] * u.AU,
        ecc=element_dict["ecc"] * u.one,
        inc=element_dict["inc"] * u.deg,
        raan=element_dict["raan"] * u.deg,
        argp=element_dict["argp"] * u.deg,
        nu=element_dict["nu"] * u.deg,
    )

    print(orbit)

    # 🌀 Plot the orbit
    fig, ax = plt.subplots(figsize=(8, 8))
    plotter = StaticOrbitPlotter(ax)
    plotter.plot(orbit, label="Asteroid Orbit")
    plt.title("Asteroid Orbit Around the Sun")
    plt.legend()
    plt.grid(True)
    plt.show()

def simulate_asteroid_orbit():
    print("🌌 Simulating orbit using Keplerian physics...")

    # Sample asteroid orbital elements (Keplerian)
    # Example: semi-major axis, eccentricity, inclination, etc.
    a = 1.2 * u.AU               # semi-major axis
    ecc = 0.4 * u.one            # eccentricity
    inc = 10 * u.deg             # inclination
    raan = 80 * u.deg            # right ascension of ascending node
    argp = 45 * u.deg            # argument of perihelion
    nu = 0 * u.deg               # true anomaly at epoch

    # Define epoch
    epoch = Time("2025-01-01", scale="tdb")

    # Create orbit object
    asteroid_orbit = Orbit.from_classical(Sun, a, ecc, inc, raan, argp, nu, epoch)

    # Propagate for 365 days
    future_orbit = asteroid_orbit.propagate(365 * u.day)

    # Plot original and future orbit
    fig, ax = plt.subplots()
    plotter = StaticOrbitPlotter(ax)
    plotter.plot(asteroid_orbit, label="Initial Orbit")
    plotter.plot(future_orbit, label="Orbit after 1 year")

    plt.title("Asteroid Orbit Prediction (Keplerian Model)")
    plt.legend()
    plt.show()

if __name__ == "__main__":
    simulate_asteroid_orbit()
