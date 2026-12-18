import streamlit as st
from gtts import gTTS
import os

st.set_page_config(page_title="Text to Voice", page_icon="🔊")

st.title("🔊 Text to Voice Converter")
st.write("Convert your text into speech easily!")

text = st.text_area("Enter your text here:")

language = st.selectbox(
    "Choose Language",
    ["English", "Hindi", "Telugu"]
)

language_codes = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te"
}

if st.button("Convert to Voice"):
    if text.strip():
        try:
            tts = gTTS(
                text=text,
                lang=language_codes[language]
            )

            tts.save("speech.mp3")

            st.success("Audio generated successfully!")

            st.audio("speech.mp3")

            with open("speech.mp3", "rb") as audio_file:
                st.download_button(
                    label="Download Audio",
                    data=audio_file,
                    file_name="speech.mp3",
                    mime="audio/mp3"
                )

        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter some text!")
        