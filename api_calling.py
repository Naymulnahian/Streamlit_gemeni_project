from google import genai
from dotenv import load_dotenv
import os ,io
from gtts import gTTS
import streamlit as st



# load env file
load_dotenv()

my_api_key=os.getenv("GEMNI_API_KEY")

# initialize client

client=genai.Client(api_key=my_api_key)
# st.write(my_api_key)


# note genarator
def note_genarator(images):
    
    prompt="""Sumarizes the picture in note  formate at mac 100 words
    make sure to add necessary makrdown to differentiate different section"""

    response=client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=images+[prompt],
        # contents="provide me a smart idea on where future goes on like which segment will boom in next 20year like Ai Ml or robotics which one will become boom in future"
    )
    return response.text

    
# for image genarator

def audio_generator(text):
    speech=gTTS(text,lang='bn',slow=False)
    audio_buffer=(io.BytesIO())
    speech.write_to_fp(audio_buffer)
    return audio_buffer


# for genaratoing quiz

def quiz_generator(image,difficulty):

    prompt = f"Generate 3 quizzes based on the {difficulty}. Make sure to add markdown to differentiate the options. Add correct answer too,after the quiz also provide currect ans"


    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=image+[prompt]
    )

    return response.text 
