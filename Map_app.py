import streamlit as st
import folium
from streamlit_folium import st_folium

st.title("중앙대 지도")

map_center = [37.0046, 127.2300]
m = folium.Map(location=map_center, zoom_start=13)

stations = [
    {"name": "원형관", "loc": [37.0013, 127.2287]},
    {"name": "중앙도서관", "loc": [37.0033, 127.2311]},
    {"name": "중앙문화관", "loc": [37.0041, 127.2288]}
]

for station in stations:
    folium.Marker(
        location=station["loc"],
        popup=station["name"],
        tooltip=station["name"]
    ).add_to(m)

st_folium(m, width=700, height=500)