import folium
from streamlit_folium import st_folium

def plot_route_map(locations_df, route_order):
    """Plot locations and optimized route on a folium map."""
    ordered = locations_df.iloc[route_order]
    start_lat, start_lon = ordered.iloc[0][['Latitude', 'Longitude']]
    route_map = folium.Map(location=[start_lat, start_lon], zoom_start=10)

    # Add markers
    for i, row in ordered.iterrows():
        folium.Marker(
            [row["Latitude"], row["Longitude"]],
            popup=f"{i+1}. {row['Name']}",
            icon=folium.Icon(color="blue" if i else "green")
        ).add_to(route_map)
    
    # Add route lines
    folium.PolyLine(
        locations=ordered[["Latitude", "Longitude"]].values,
        color="red",
        weight=3,
        opacity=0.8
    ).add_to(route_map)

    st_folium(route_map, width=700, height=500)
