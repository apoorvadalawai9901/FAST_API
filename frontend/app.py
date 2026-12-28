import streamlit as st
import requests

st.title("Hello, this is basic web page")
st.write("This is a simple web page built with Streamlit.")

name=st.text_input("Enter your name:")
st.write("welcome",name)
age=st.number_input("Enter your age:",min_value=0,max_value=120)
st.write("Your age is :",age)

marks=st.slider("Select your marks:",0,100)
st.write("Your marks are:",marks)
course=st.selectbox("Select your course",["BCA","BSC","BCom"])
st.write("selected couurse:",course)

if st.button("Submit"):
    st.success("submitted successfully")
else:
    st.warning("Please fill the form and submit")
