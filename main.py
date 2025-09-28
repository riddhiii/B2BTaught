#importing all the necessary libraries
import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

#loading the environment variables from .env file
load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

#setting the title of the app
st.title("AI Recipe Generator")
st.write("Get healthy recipe ideas powered by Gemini-2.5")

st.text_input("Enter your ingredients or preferences:", key="user_input")

if st.button("Generate Recipe"):
    response = model.generate_content("What are some healthy dinner ideas? include ingredients, instructions, and nutritional information.")
    st.write(response.text)