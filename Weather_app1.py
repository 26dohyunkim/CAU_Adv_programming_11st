import streamlit as st
import requests

API_KEY = "3489e46f2a5ed8be27dba9a8516b655f"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city_name):
    params = {"q": city_name, "appid": API_KEY, "units": "metric", "lang": "kr"}
    response = requests.get(BASE_URL, params=params)
    return response.json() if response.status_code == 200 else None

st.title("실시간 날씨 앱")
city = st.text_input("도시 이름을 입력하세요:")

if st.button("날씨 확인"):
    if city:
        data = get_weather(city)
        if data:
            st.write(f"### {city.capitalize()}의 현재 기온: {data['main']['temp']}°C")
            st.write(f"상태: {data['weather'][0]['description']}")
        else:
            st.error("도시 정보를 찾을 수 없습니다.")