import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title='Weather App' , page_icon='⛅')

API_KEY = os.getenv('WEATHER_API_KEY')

st.title('Weather App ⛅')

st.write('Enter The City Name')

city = st.text_input('City').strip()

API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if(st.button('Fetch Weather Data')):
    response = requests.get(API_URL)
    if(response.status_code == 200):
    #print(response)
        data = response.json()
        st.success('Weather Data Fetched Successfully')

        #Fetch the weather details in variable
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather = data['weather'][0]['main']
        name = data['name']
        country = data['sys']['country']

        st.subheader(f'Weather for 🏙️{city},{country}')

        col1, col2, = st.columns(2)
        col3, col4 = st.columns(2)
        col1.metric('Temperature' , f'🌡️{temperature}°C')  #--->this st.metric is used to get numeric value
        col2.metric('Humidity' , f'💦{humidity}%')
        col3.metric('Wind Speed' , f'🍃{wind_speed} m/s')
        col4.metric('Weather' , f'🌥️{weather}')
    else:
        st.error('Invalid City Name')