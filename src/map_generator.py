import pandas as pd
import folium

CSV_FILE = "../data/vehicle_locations.csv"

df = pd.read_csv(CSV_FILE)

latest = df.iloc[-1]

center_lat = latest["latitude"]
center_lon = latest["longitude"]

vehicle_map = folium.Map(
    location=[center_lat, center_lon],
    zoom_start=15
)

# Current Vehicle Marker

folium.Marker(
    [center_lat, center_lon],
    popup="Current Vehicle Location",
    tooltip="Vehicle"
).add_to(vehicle_map)

# Route Tracking

route_points = []

for _, row in df.iterrows():
    route_points.append(
        [row["latitude"], row["longitude"]]
    )

folium.PolyLine(
    route_points,
    weight=5
).add_to(vehicle_map)

vehicle_map.save(
    "../dashboard/vehicle_map.html"
)

print("Map Generated Successfully")