import math
import pandas as pd

# 1. Landmark Data
INDORE_LANDMARKS = {
    "Rajwada Palace": {"lat": 22.7196, "lon": 75.8577},
    "56 Dukan": {"lat": 22.7244, "lon": 75.8839},
    "Khajrana Ganesh Temple": {"lat": 22.7317, "lon": 75.9080},
    "Pipliyapala Regional Park": {"lat": 22.6685, "lon": 75.8520},
    "Annapurna Temple": {"lat": 22.6938, "lon": 75.8335}
}

def get_landmark_coordinates(landmark_name):
    """Retrieves coordinates for a selected landmark."""
    return INDORE_LANDMARKS.get(landmark_name)

# 2. Distance Math
def calculate_haversine(lat1, lon1, lat2, lon2):
    R = 6371.0 # Earth's radius
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)
    
    a = math.sin(delta_phi / 2)**2 + \
        math.cos(phi1) * math.cos(phi2) * \
        math.sin(delta_lambda / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

# 3. Search Logic
def find_nearest_sensors(landmark_coords, sensor_df):
    user_lat = landmark_coords['lat']
    user_lon = landmark_coords['lon']
    
    # Calculate distance for each row
    sensor_df['distance_km'] = sensor_df.apply(
        lambda row: calculate_haversine(user_lat, user_lon, row['latitude'], row['longitude']),
        axis=1
    )
    
    return sensor_df.sort_values(by='distance_km').head(5)

import pandas as pd

def calculate_averages(sensor_df):
    """
    Calculates the average of AQI, PM2.5, PM10, Temperature, and Humidity.
    Returns a dictionary of averages.
    """
    if sensor_df.empty:
        return None
    
    # Specify the columns you want to average
    target_columns = ['aqi_value', 'pm25_value', 'pm10_value', 'temperature', 'humidity']
    
    # Calculate means (averages) for these columns
    # numeric_only=True ensures we don't try to average text columns like 'location_name'
    averages = sensor_df[target_columns].mean()
    
    # Return as a dictionary for easy use in your app
    return averages.to_dict()# not neccessary