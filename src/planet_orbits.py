# src/planet_orbits.py

import numpy as np

def get_earth_position(jd):
    """
    Approximate Earth's position in AU on a given Julian Day using circular orbit.
    """
    # Earth's orbital elements (simplified)
    a = 1.0  # AU
    e = 0.0167
    i = 0  # deg
    om = 0
    w = 102.9372
    M = ((jd - 2451545.0) * 0.9856076686) % 360  # degrees per day since J2000.0

    from src.orbit_math import kepler_to_cartesian
    return kepler_to_cartesian(a, e, i, om, w, M)
