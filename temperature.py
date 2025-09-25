import streamlit as st
st.title("Welcome to Gulzaman Temperature Calculator")
unit = st.radio("Select Unit for Temp: ",["Farenhite","Celsius","kelvin"])
if unit =="Celsius":
    temp_celsius = st.number_input("Enter Temperature in Celsius")
elif unit == "kelvin":
        temp_kelvin = st.number_input("Enter Temperature in Kelvin")
elif unit =="Farenhite":
    temp_farenhite = st.number_input("Enter Temperature in Farenhite")
button = st.button("Convert")

if button:
    if unit == "Celsius":
        farenhite = 9/5*temp_celsius+32
        st.write("Temperature in Farenhite: ", farenhite)
        kelvin = temp_celsius+273.15
        st.write("Temperature in Kelvin: ",kelvin)
    elif unit == "Farenhite":
        celcius =  (temp_farenhite-32)*5/9
        st.write("Temperature in Farenhite: ",celcius)
        kelvin = (temp_farenhite - 32) * 5 / 9 + 273.15
        st.write("Temperature in Kelvin: ", kelvin )

    elif unit == "kelvin":
        celsius_k = temp_kelvin-273.15
        st.write("Temperature in Celsius: ",celsius_k)
        farenhite_k = (temp_kelvin-273.15)*9/5+32
        st.write("Temperature in Farenhite:" ,farenhite_k)
