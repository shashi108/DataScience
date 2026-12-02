import streamlit as st
import os
import pathlib
import textwrap
from PIL import Image

import os
os.environ['GEMINI_API_KEY'] = 'AQ.Ab8RN6Keo3Ob5Y4Q7lKk4woNpcdg-yUNP8rR4RK5mwLwXu6wTw'
import google.generativeai as genai
genai.configure(api_key=os.environ['GEMINI_API_KEY'])
#%%%%%%%%%%%%%%%%
## Function to load google model and get respones
def get_gemini_response(input,image):
    model=genai.GenerativeModel("models/gemini-3.5-flash-lite") 
    if input!="":
       response = model.generate_content([input,image])
    else:
       response = model.generate_content(image)
    return response.text

#%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
##initialize our streamlit app

st.set_page_config(page_title=" Image to text content generation App")

st.header("Shashi AI IMAGE APP")
input=st.text_input("Input Prompt: ",key="input")
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png","avif"])
image=""  
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image.", use_container_width=True)

submit=st.button("Explain me about the image")

if submit:
   
    response=get_gemini_response(input,image)
    st.subheader("The Response is")
    st.write(response)