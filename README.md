# AI Language Translator with TTS (Streamlit)

A **web-based AI Language Translator** built using **Streamlit**, **Deep Translator**, and **gTTS** that allows users to translate text between multiple languages, listen to the translated output with **Text-to-Speech (TTS)**, copy it to the clipboard, and reset fields — all from a clean, responsive web interface.

---

## Features

✅ **Multi-language Translation** – Supports English, Urdu, French, Spanish, German, Arabic, Hindi, and Chinese (extendable).  
✅ **Real-time Translation** – Translates input text instantly using Google Translate.  
✅ **Text-to-Speech (TTS)** – Plays audio for translated text directly in the browser.  
✅ **Clipboard Copy** – Quickly copy translated text with one click.  
✅ **Clear Button** – Reset input/output fields smoothly without refreshing the app.  
✅ **Modern UI** – Responsive design that works on desktop, tablet, and mobile.

---

## Tech Stack

- **Frontend & UI:** [Streamlit](https://streamlit.io/)  
- **Translation Engine:** [Deep Translator (Google Translate)](https://pypi.org/project/deep-translator/)  
- **Speech Generation:** [gTTS (Google Text-to-Speech)](https://pypi.org/project/gTTS/)  
- **Clipboard Support:** [Pyperclip](https://pypi.org/project/pyperclip/)  

---

## Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/abdullah-304/ai-language-translator.git
cd ai-language-translator

2️⃣ Install Dependencies
Make sure you have Python 3.8+ installed, then run:
pip install streamlit deep-translator gTTS pyperclip

3️⃣ Run the App
streamlit run Lang_Translator_App.py

4️⃣ Open in Browser
Go to the link shown in the terminal (usually http://localhost:8501).

Usage:
Enter text in any language in the input box.

Select a target language from the dropdown.

Click Translate → The translated text appears below.

Click Speak → Listen to the translation using TTS.

Click Copy → Instantly copy the translated text to clipboard.

Click Clear → Reset input/output fields to start fresh.

 Use Cases:
Students & Researchers: Translate study material into their native language.

Travelers: Communicate with locals in a foreign country.

Content Creators: Generate subtitles or captions in multiple languages.

Language Learners: Listen to correct pronunciation while learning new words.

