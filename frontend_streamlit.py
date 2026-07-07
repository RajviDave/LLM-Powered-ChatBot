import streamlit as st
from chatbot import generate_restaurant

st.title("Restaurant Name Generator")

cuisine = st.sidebar.selectbox("Pick a cuisine",("Indian","Italian","Mexican","Arabic"))

if cuisine:
    response =  generate_restaurant(cuisine)
    st.header(response['restaurant_name'].strip())
    menu_items = response['menu_items'].split(",")
    st.write("**Menu Items**")
    for item in menu_items:
        st.write("-",item)