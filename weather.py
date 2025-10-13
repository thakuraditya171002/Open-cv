import streamlit as st
import requests

st.title("My Weather Info...! 🌦️ ")

api_key="d1b6732471df9375f6fc27ad232a2e55"

import streamlit as st

indian_cities =[
        "New Delhi",
        "Mumbai",
        "Kolkata",
        "Chennai",
        "Bengaluru",
        "Hyderabad",
        "Ahmedabad",
        "Pune",
        "Jaipur",
        "Surat",
        "Lucknow",
        "Kanpur",
        "Nagpur",
        "Indore",
        "Bhopal",
        "Patna",
        "Vadodara",
        "Coimbatore",
        "Visakhapatnam",
        "Chandigarh",
        "Guwahati",
        "Raipur",
        "Ranchi",
        "Dehradun",
        "Shimla",
        "Agra",
        "Varanasi",
        "Amritsar",
        "Mysuru",
        "Thiruvananthapuram"
    ]


choose=st.selectbox("Choose your City: ", indian_cities)

if choose:
    url=f"https://api.openweathermap.org/data/2.5/weather?q={choose}&appid={api_key}"
    response=requests.get(url)
    if response.status_code==200:
        st.write("Api Key is Working")
        # st.json(response.json())
        weather_info=response.json()
        st.json(weather_info["main"])
    else:
        st.write("Something went Wrong..")
