import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import pyperclip
import base64
import os

# ------------------------------
# Supported Languages
# ------------------------------
LANGUAGES = {
    'English': 'en', 'Urdu': 'ur', 'French': 'fr',
    'Spanish': 'es', 'German': 'de', 'Arabic': 'ar',
    'Hindi': 'hi', 'Chinese': 'zh-CN'
}

# ------------------------------
# Streamlit App Layout
# ------------------------------
st.set_page_config(page_title="AI Language Translator", page_icon="🌐", layout="centered")
st.title("🌐 AI LANGUAGE TRANSLATOR WITH TTS")

# ------------------------------
# Initialize Session State
# ------------------------------
if "input_text" not in st.session_state:
    st.session_state.input_text = ""
if "translated_text" not in st.session_state:
    st.session_state.translated_text = ""
if "selected_lang" not in st.session_state:
    st.session_state.selected_lang = "Urdu"

# ------------------------------
# Input Section
# ------------------------------
st.session_state.input_text = st.text_area("✍️ Enter Text:", value=st.session_state.input_text, height=150)
st.session_state.selected_lang = st.selectbox("🌎 Select Target Language:", list(LANGUAGES.keys()), 
                                             index=list(LANGUAGES.keys()).index(st.session_state.selected_lang))

translated_text_placeholder = st.empty()
status_placeholder = st.empty()

# ------------------------------
# Translate Function
# ------------------------------
def translate_text():
    try:
        target_lang = LANGUAGES.get(st.session_state.selected_lang, 'en')
        translated = GoogleTranslator(source='auto', target=target_lang).translate(st.session_state.input_text)
        st.session_state.translated_text = translated
    except Exception as e:
        st.error(f"❌ Translation Error: {str(e)}")
        st.session_state.translated_text = ""

# ------------------------------
# Text-to-Speech Function
# ------------------------------
def speak_text():
    try:
        target_lang = LANGUAGES.get(st.session_state.selected_lang, 'en')
        tts = gTTS(text=st.session_state.translated_text, lang=target_lang)
        tts.save("translated.mp3")
        with open("translated.mp3", "rb") as f:
            audio_data = f.read()
        b64 = base64.b64encode(audio_data).decode()
        md = f"""
        <audio controls autoplay>
        <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
        </audio>
        """
        st.markdown(md, unsafe_allow_html=True)
    except Exception as e:
        st.error(f"❌ TTS Error: {str(e)}")

# ------------------------------
# Buttons Layout
# ------------------------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("✅ Translate"):
        if st.session_state.input_text.strip():
            translate_text()
            translated_text_placeholder.text_area("📜 Translated Text:", 
                                                  value=st.session_state.translated_text, 
                                                  height=150, disabled=True)
            status_placeholder.success("✅ Translation complete.")
        else:
            status_placeholder.warning("❗ Please enter text first.")

with col2:
    if st.button("🔊 Speak"):
        if st.session_state.translated_text:
            speak_text()
            status_placeholder.info("🔊 Speaking translation...")
        else:
            status_placeholder.warning("❗ No translated text available.")

with col3:
    if st.button("📋 Copy"):
        if st.session_state.translated_text:
            pyperclip.copy(st.session_state.translated_text)
            status_placeholder.success("✅ Text copied to clipboard!")
        else:
            status_placeholder.warning("❗ No text to copy.")

with col4:
    if st.button("🧹 Clear"):
        st.session_state.input_text = ""
        st.session_state.translated_text = ""
        translated_text_placeholder.empty()
        status_placeholder.info("🧹 Fields cleared.")
