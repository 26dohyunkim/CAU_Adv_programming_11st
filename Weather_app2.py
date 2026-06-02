import streamlit as st
import requests

API_KEY = "3489e46f2a5ed8be27dba9a8516b655f"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city_name):
    params = {"q": city_name, "appid": API_KEY, "units": "metric", "lang": "kr"}
    response = requests.get(BASE_URL, params=params)
    return response.json() if response.status_code == 200 else None

st.title("상세 날씨 대시보드")
city = st.text_input("도시 이름을 입력하세요:")

if st.button("날씨 확인"):
    if city:
        data = get_weather(city)
        if data:
            temp = data["main"]["temp"]
            feels_like = data["main"]["feels_like"]
            humidity = data["main"]["humidity"]
            wind_speed = data["wind"]["speed"]
            description = data["weather"][0]["description"]
            pressure = data["main"]["pressure"]

            st.subheader(f"{city.capitalize()}의 날씨 정보")

            col1, col2, col3 = st.columns(3)
            col1.metric("현재 기온", f"{temp}°C")
            col2.metric("체감 온도", f"{feels_like}°C")
            col3.metric("습도", f"{humidity}%")

            st.write(f"### 상태: {description}")
            st.info(f"풍속: {wind_speed} m/s | 기압: {pressure} hPa")
        else:
            st.error("도시 정보를 찾을 수 없습니다.")