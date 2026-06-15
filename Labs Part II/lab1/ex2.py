#!/usr/bin/env python3
"""
Exercise 2 - GNSS satellite elevation and azimuth.

Given:
- satellite ECEF coordinates Xsat, Ysat, Zsat [m]
- receiver geodetic coordinates latitude, longitude, height on WGS84

The script computes:
1. receiver ECEF coordinates Xi, Yi, Zi
2. local ENU coordinates of the satellite relative to the receiver
3. satellite elevation and azimuth
"""

from math import atan2, cos, degrees, radians, sin, sqrt


# WGS84 ellipsoid parameters
A_WGS84 = 6378137.0
F_WGS84 = 1.0 / 298.257223
E2_WGS84 = 2.0 * F_WGS84 - F_WGS84**2


def dms_to_decimal_degrees(degrees_value, minutes, seconds):
    """Convert degrees, minutes, seconds to decimal degrees."""
    sign = -1.0 if degrees_value < 0 else 1.0
    return sign * (abs(degrees_value) + minutes / 60.0 + seconds / 3600.0)


def geodetic_to_ecef(latitude_rad, longitude_rad, height_m):
    """Convert WGS84 geodetic coordinates to ECEF coordinates."""
    sin_lat = sin(latitude_rad)
    cos_lat = cos(latitude_rad)
    sin_lon = sin(longitude_rad)
    cos_lon = cos(longitude_rad)

    w = sqrt(1.0 - E2_WGS84 * sin_lat**2)
    n = A_WGS84 / w

    x = (n + height_m) * cos_lat * cos_lon
    y = (n + height_m) * cos_lat * sin_lon
    z = (n * (1.0 - E2_WGS84) + height_m) * sin_lat

    return x, y, z


def ecef_to_enu(dx, dy, dz, latitude_rad, longitude_rad):
    """Rotate the ECEF vector satellite-receiver into local ENU coordinates."""
    sin_lat = sin(latitude_rad)
    cos_lat = cos(latitude_rad)
    sin_lon = sin(longitude_rad)
    cos_lon = cos(longitude_rad)

    east = -sin_lon * dx + cos_lon * dy
    north = -sin_lat * cos_lon * dx - sin_lat * sin_lon * dy + cos_lat * dz
    up = cos_lat * cos_lon * dx + cos_lat * sin_lon * dy + sin_lat * dz

    return east, north, up


def elevation_azimuth(east, north, up):
    """Compute elevation and azimuth in degrees from ENU coordinates."""
    horizontal_distance = sqrt(east**2 + north**2)
    elevation = degrees(atan2(up, horizontal_distance))

    # Azimuth is measured clockwise from North.
    azimuth = degrees(atan2(east, north))
    if azimuth < 0.0:
        azimuth += 360.0

    return elevation, azimuth


def main():
    # Input data from LAB
    xsat = 17485397.829
    ysat = 6573222.932
    zsat = 17921233.429

    latitude_deg = dms_to_decimal_degrees(44, 3, 38.114)
    longitude_deg = dms_to_decimal_degrees(7, 39, 20.605)
    height_m = 0.0

    latitude_rad = radians(latitude_deg)
    longitude_rad = radians(longitude_deg)

    xi, yi, zi = geodetic_to_ecef(latitude_rad, longitude_rad, height_m)

    dx = xsat - xi
    dy = ysat - yi
    dz = zsat - zi

    east, north, up = ecef_to_enu(dx, dy, dz, latitude_rad, longitude_rad)
    elevation, azimuth = elevation_azimuth(east, north, up)

    print("Station geodetic coordinates")
    print(f"  latitude  = {latitude_deg:.10f} deg = {latitude_rad:.10f} rad")
    print(f"  longitude = {longitude_deg:.10f} deg = {longitude_rad:.10f} rad")
    print(f"  height    = {height_m:.3f} m")
    print()

    print("Station ECEF coordinates")
    print(f"  Xi = {xi:.3f} m")
    print(f"  Yi = {yi:.3f} m")
    print(f"  Zi = {zi:.3f} m")
    print()

    print("Satellite local ENU coordinates")
    print(f"  e = {east:.3f} m")
    print(f"  n = {north:.3f} m")
    print(f"  u = {up:.3f} m")
    print()

    print("Result")
    print(f"  Elevation = {elevation:.6f} deg")
    print(f"  Azimuth   = {azimuth:.6f} deg")


if __name__ == "__main__":
    main()
