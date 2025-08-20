# src/orbit_math.py

import numpy as np

def kepler_to_cartesian(a, e, i, om, w, M):
    """
    Convert Keplerian elements to Cartesian coordinates.
    Angles in degrees.
    """
    i = np.radians(i)
    om = np.radians(om)
    w = np.radians(w)
    M = np.radians(M)

    # Solve Kepler’s Equation for Eccentric Anomaly
    E = M
    for _ in range(10):  # Newton-Raphson
        E = E - (E - e*np.sin(E) - M)/(1 - e*np.cos(E))

    # True anomaly
    v = 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2))
    r = a * (1 - e*np.cos(E))

    # Position in orbital plane
    x_orb = r * np.cos(v)
    y_orb = r * np.sin(v)
    z_orb = 0

    # Rotation matrix
    cos_w, sin_w = np.cos(w), np.sin(w)
    cos_i, sin_i = np.cos(i), np.sin(i)
    cos_om, sin_om = np.cos(om), np.sin(om)

    # Convert to Ecliptic coordinates
    x = (cos_om*cos_w - sin_om*sin_w*cos_i)*x_orb + (-cos_om*sin_w - sin_om*cos_w*cos_i)*y_orb
    y = (sin_om*cos_w + cos_om*sin_w*cos_i)*x_orb + (-sin_om*sin_w + cos_om*cos_w*cos_i)*y_orb
    z = (sin_w*sin_i)*x_orb + (cos_w*sin_i)*y_orb

    return x, y, z

def propagate_orbit(a, e, i, om, w, M0, n, t0, times):
    """
    Propagates the orbit using mean motion and returns heliocentric positions at given times.

    Parameters:
    - a: semi-major axis (au)
    - e: eccentricity
    - i: inclination (deg)
    - om: longitude of ascending node (deg)
    - w: argument of perihelion (deg)
    - M0: mean anomaly at epoch (deg)
    - n: mean motion (deg/day)
    - t0: epoch time (Julian date)
    - times: array of Julian dates to propagate to

    Returns:
    - positions: list of [x, y, z] coordinates at each time
    """

    def solve_kepler(M, e, tol=1e-6):
        E = M if e < 0.8 else np.pi
        for _ in range(100):
            dE = (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
            E -= dE
            if abs(dE) < tol:
                break
        return E

    i = np.radians(i)
    om = np.radians(om)
    w = np.radians(w)

    positions = []

    for t in times:
        M = M0 + n * (t - t0)  # Mean anomaly at time t
        M = np.radians(M % 360)
        E = solve_kepler(M, e)

        # Compute position in orbital plane
        r = a * (1 - e * np.cos(E))
        x_orb = r * np.cos(E - e)
        y_orb = r * np.sqrt(1 - e**2) * np.sin(E)

        # Convert to heliocentric ecliptic coordinates
        x = (np.cos(om) * np.cos(w) - np.sin(om) * np.sin(w) * np.cos(i)) * x_orb + \
            (-np.cos(om) * np.sin(w) - np.sin(om) * np.cos(w) * np.cos(i)) * y_orb
        y = (np.sin(om) * np.cos(w) + np.cos(om) * np.sin(w) * np.cos(i)) * x_orb + \
            (-np.sin(om) * np.sin(w) + np.cos(om) * np.cos(w) * np.cos(i)) * y_orb
        z = (np.sin(w) * np.sin(i)) * x_orb + (np.cos(w) * np.sin(i)) * y_orb

        positions.append([x, y, z])

    return np.array(positions)