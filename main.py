import streamlit as st
import plotly.express as px
from fetch_data import get_data
from datetime import datetime

st.title("Weather Forecast for the Next Days")
place = st.text_input("Place: ")
days = st.slider("Forecast Days", min_value=1,
                max_value=5, 
                help = "Select the number of days for forecast"
                )
option = st.selectbox("Select data to view", ("Temperature", "Sky"))

st.subheader(f"{option} in {place} for next {days} days")

try:
    if place:
        filtered_data = get_data(place, days)


        if(option=="Temperature"):
            temperatures = [dict["main"]["temp"]/10 for dict in filtered_data]
            timestamps = [dict["dt"] for dict in filtered_data]

            dates = [datetime.fromtimestamp(timestamp) for timestamp in timestamps ]
            
            figure = px.line(x=dates, y=temperatures, labels={"x": "Dates", "y": "Temperature(C)"})
            st.plotly_chart(figure)
        elif option=="Sky":
            sky_conditions = [dict["weather"][0]["main"] for dict in filtered_data]
            images = {
                "Clear": "images/clear.png",
                "Clouds": "images/cloud.png",
                "Rain": "images/rain.png",
                "Snow": "images/snow.png",
            }
            image_paths = [images[condition] for condition in sky_conditions]
            st.image(image_paths, width=115)

except KeyError:
    st.info("Oh.. You entered a non-existing place")

        
