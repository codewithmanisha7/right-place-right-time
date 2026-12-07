import streamlit as st
from datetime import datetime
from google import genai

client = genai.Client(api_key="PASTE_KEY_HERE")

query = st.text_input("What do you need?(food,shop,etc.)")
place = st.text_input("Which city or area?")
now = datetime.now().strftime("%")
st.write("Current time:",now)

if st.button("Get answer"):
   prompt = (
     "Query:" + query +".Place:"+ place + ". Time: " + now + "."
     "Give ONE best recommendation for this exact time and place,"
     "and a short reason why it fits this time. Max 3 lines."
)
response = client.models.generate_content(
  model="gemini-3.5-flash-lite",
  contents=prompt
)
st.write(response.text)

