import streamlit as st
import pandas as pd
from modules.geocode import geocode_address
from modules.routing import get_optimized_route
from modules.map_utils import plot_route_map

# Page setup
st.set_page_config(page_title="Get Routes Optimizer", layout="wide")

st.title("🗺️ Route Optimizer App")
st.markdown("Find the best route visiting multiple stores starting from your address.")

# Collapsible sidebar input
with st.sidebar.expander("⚙️ Input Settings", expanded=True):
    uploaded_file = st.file_uploader("📂 Upload your CSV (Name, Latitude, Longitude):", type=["csv"])
    start_address = st.text_input("🏁 Start address:")
    end_address = st.text_input("🏁 End address (optional):")
    optimize = st.button("🚀 Optimize Route")

# Run optimization only when button clicked
if optimize and uploaded_file and start_address:
    stores_df = pd.read_csv(uploaded_file)
    
    with st.spinner("🔍 Getting coordinates..."):
        start_coords = geocode_address(start_address)
        end_coords = geocode_address(end_address) if end_address else None

    if not start_coords:
        st.error("❌ Could not locate the start address. Please try again.")
    elif end_address and not end_coords:
        st.error("❌ Could not locate the end address. Please try again.")
    else:
        locations = []
        names = []

        if start_coords:
            locations.append(start_coords)
            names.append("Start")

        for _, row in stores_df.iterrows():
            locations.append((row["Latitude"], row["Longitude"]))
            names.append(row["Name"])

        if end_coords:
            locations.append(end_coords)
            names.append("End")

        with st.spinner("🧭 Calculating optimized route..."):
            route_order, total_dist = get_optimized_route(locations)

        ordered_df = pd.DataFrame({
            "Name": [names[i] for i in route_order],
            "Latitude": [locations[i][0] for i in route_order],
            "Longitude": [locations[i][1] for i in route_order]
        })

        st.success(f"✅ Route optimized! Total distance ≈ {total_dist:.2f} km")

        # Display map and route list side by side
        col1, col2 = st.columns([2, 1])
        with col1:
            plot_route_map(ordered_df, list(range(len(ordered_df))))
        with col2:
            st.write("### 📍 Order of Visits")
            st.table(ordered_df["Name"])

elif optimize:
    st.warning("⚠️ Please upload a CSV and enter a start address before optimizing.")
else:
    st.info("👆 Use the sidebar to upload data and click 'Optimize Route' when ready.")

