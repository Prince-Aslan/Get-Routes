from geopy.geocoders import Nominatim
import time

def geocode_address(address):
    """Geocode an address to (lat, lon) using OpenStreetMap Nominatim."""
    geolocator = Nominatim(user_agent="route_optimizer_app")
    try:
        location = geolocator.geocode(address)
        if location:
            return (location.latitude, location.longitude)
    except Exception as e:
        print(f"Geocoding error: {e}")
    time.sleep(1)  # prevent rate-limit
    return None
