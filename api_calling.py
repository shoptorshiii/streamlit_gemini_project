import streamlit as st
from google import genai
import os,io
from gtts import gTTS
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
my_api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=my_api_key)

#note summary
def note_generator(images):
    prompt= """Summarize the picture in note format
    and make it concise and easy to understand in 100 words
    make sure to add markdown to differntiate between different sections and make it more readable"""
    
    response = client.models.generate_content(
        model="gemini-3-flash-preview",  
        contents=[images, prompt] 
    )
    return response.text


def audio_transcription(text):
    speech=gTTS(text, lang='en', slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer

def quiz_generator(image, difficulty):
    prompt = f"""Generate a quiz based on the content of the images provided. 
    The quiz should be of {difficulty} difficulty level and should include a variety of question types such as multiple choice, true/false, and short answer. 
    Ensure that the questions are clear and concise, and cover the key concepts from the images. At least 5 questions should be generated, and the answers should be provided at the end of the quiz.
    Add markdown formatting to differentiate between questions and answers and make it more readable."""
    
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[image, prompt]
    )
    return response.text
