import streamlit as st          

# Set page config
st.set_page_config(page_title="AQI Dashboard", layout="wide")

st.title("🌍 Remote Sensor AQI Dashboard")



import streamlit as st
import pandas as pd
import src.calculations as calc # Assuming the above code is in calculation.py
import src.database as db # this is basically relative path

# --- STEP 1: Database Connection ---
# Use the get_connection function we built previously
engine = db.get_connection()

# --- STEP 2: User Input ---
st.title("Indore AQI Finder")



# Using a selectbox is safer than manual input for fixed landmarks
landmark_name = st.selectbox("Select a Landmark:", list(calc.INDORE_LANDMARKS.keys()))
coords = calc.get_landmark_coordinates(landmark_name)

if st.button("Find Nearest 5 Sensors"):
    # 1. Fetch data from MySQL
    query = "SELECT * FROM Indore"
    sensor_df = pd.read_sql(query, engine)
    
    if not sensor_df.empty:
        # 2. Run the calculation for nearest 5
        nearest_5 = calc.find_nearest_sensors(coords, sensor_df)
        
        # 3. Show Results Table
        st.write(f"### 📍 Sensors closest to {landmark_name}")
        st.dataframe(nearest_5[['location_name', 'aqi_value','pm25_value','pm10_value', 'humidity','temperature','distance_km']])
        
        # 4. Calculate and Show Averages BELOW the table
        st.markdown("---") # Visual separator line
        st.write(f"### 📊 Area-Wide Averages")
        
        # Calculate averages using the function in calculation.py
        avg_data = calc.calculate_averages(sensor_df)
        
        # Create 5 columns for the metrics
        col1, col2, col3, col4, col5 = st.columns(5)
        
        col1.metric("Avg AQI", f"{avg_data['aqi_value']:.1f}")
        col2.metric("PM2.5", f"{avg_data['pm25_value']:.1f}")
        col3.metric("PM10", f"{avg_data['pm10_value']:.1f}")
        col4.metric("Humidity", f"{avg_data['humidity']:.1f}%")
        col5.metric("Temp", f"{avg_data['temperature']:.1f}°C")
        
    else:
        st.error("No data found in the 'Indore' table.")


        #--- Streamlit UI ---
if st.button("🔄 Update Live Readings"):
    with st.spinner("Fetching live sensor updates..."):
        msg = db.update_realtime_data()
        st.success(msg)
        #st.rerun()