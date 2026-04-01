import streamlit as st
import pandas as pd
import random
#from faker import Faker -> removed
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, Float, Numeric, DateTime, func, insert

# 1. Initialize Metadata
metadata = MetaData() 
 
# 2. Defining engine and connection 
def get_connection():
    # This safer way checks if the key exists first
    if "connections" in st.secrets and "mysql" in st.secrets["connections"]:
        creds = st.secrets["connections"]["mysql"]
    else:
        st.error("Secrets not found! Check your .streamlit/secrets.toml file.")
        st.stop()
    
    connection_string = f"mysql+pymysql://{creds['username']}:{creds['password']}@{creds['hostname']}:{creds['port']}/{creds['database']}"
    return create_engine(connection_string)
    # Create the engine (echo=True is helpful for debugging/learning)
    return create_engine(connection_string, echo=True)

# 3. Table Definition (Stays the same, SQLAlchemy handles the translation to MySQL)
Indore = Table(
    "Indore",
    metadata, 
    Column('id', Integer, primary_key=True, autoincrement=True),
    Column('sensor_id', String(50), nullable=False), 
    Column('aqi_value', Integer, nullable=False),
    Column('pm25_value', Float),
    Column('pm10_value', Float),
    Column('temperature', Float),
    Column('humidity', Float),
    Column('location_name', String(100)),
    Column('latitude', Numeric(10, 8)), 
    Column('longitude', Numeric(11, 8)), 
    Column('timestamp', DateTime, server_default=func.now())
)

from sqlalchemy import update

def update_realtime_data():
    engine = get_connection()
    
    # 1. Get all existing sensor IDs from the database
    with engine.connect() as conn:
        result = conn.execute(Indore.select())
        existing_rows = result.fetchall()

    if not existing_rows:
        return "No sensors found to update. Please generate sensors first!"

    # 2. Update each sensor with a new random AQI/Weather value
    with engine.begin() as conn:
        for row in existing_rows:
            # Generate new values for this specific sensor
            new_values = {
                "aqi_value": random.randint(20, 250),
                "pm25_value": round(random.uniform(5.0, 150.0), 2),
                "pm10_value": round(random.uniform(10.0, 200.0), 2),
                "temperature": round(random.uniform(15.0, 40.0), 1),
                "humidity": round(random.uniform(30.0, 90.0), 1),
                "timestamp": func.now() # Update the time to 'now'
            }
            
            # Execute the UPDATE where the ID matches
            stmt = update(Indore).where(Indore.c.id == row.id).values(new_values)
            conn.execute(stmt)
            
    return f"Successfully updated {len(existing_rows)} sensors with live data!"