# src/impact_risk.py

import numpy as np
from datetime import datetime, timedelta
from src.orbit_math import kepler_to_cartesian
from src.planet_orbits import get_earth_position

def convert_elements_list_to_dict(elements_list):
    """
    Convert list of dicts to a single dict: {name: value}
    """
    return {entry['name']: entry['value'] for entry in elements_list}

def compute_impact_risk(elements_list, num_days=730, threshold_au=0.01):
    """
    Estimate the risk of impact by simulating orbit and comparing distance from Earth.
    
    Args:
        elements_list (list): List of Keplerian element dictionaries from JPL
        num_days (int): Days to simulate into future
        threshold_au (float): Distance considered a potential impact
    
    Returns:
        risk_events (list): List of (date, distance) tuples below threshold
    """
    elements = convert_elements_list_to_dict(elements_list)

    try:
        a = float(elements['a'])       # AU
        e = float(elements['e'])       # eccentricity
        i = float(elements['i'])       # deg
        om = float(elements['om'])     # longitude of ascending node
        w = float(elements['w'])       # argument of perihelion
        M0 = float(elements['ma'])     # mean anomaly at epoch
        n = float(elements['n'])       # deg/day
        epoch_jd = float(elements['tp'])  # Julian date of perihelion
    except KeyError as e:
        raise ValueError(f"Missing required orbital element: {e}")

    risk_events = []

    for day in range(num_days):
        jd = epoch_jd + day
        M = M0 + n * day

        asteroid_xyz = kepler_to_cartesian(a, e, i, om, w, M)
        earth_xyz = get_earth_position(jd)

        distance = np.linalg.norm(np.array(asteroid_xyz) - np.array(earth_xyz))
        if distance <= threshold_au:
            date = datetime(2000, 1, 1) + timedelta(days=(jd - 2451545.0))  # Convert JD to datetime
            risk_events.append((date.strftime('%Y-%m-%d'), round(distance, 6)))

    return risk_events
