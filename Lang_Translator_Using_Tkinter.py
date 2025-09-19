from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
from gtts import gTTS
import os
import pyperclip  # for copying text

# Supported languages
LANGUAGES = {
    'English': 'en', 'Urdu': 'ur', 'French': 'fr',
    'Spanish': 'es', 'German': 'de', 'Arabic': 'ar',
    'Hindi': 'hi', 'Chinese': 'zh-CN'
}

# Main window setup
root = Tk()
root.title("AI LANGUAGE TRANSLATOR WITH TTS")
root.geometry("650x550")
root.config(bg="#e0f7fa")

# Function: Translate Only
def translate_text():
    try:
        input_text = text_input.get("1.0", END).strip()
        selected_lang = lang_box.get()
        target_lang = LANGUAGES.get(selected_lang, 'en')
        
        if not input_text:
            status_label.config(text="❗ Please enter text.")
            return
        
        translated = GoogleTranslator(source='auto', target=target_lang).translate(input_text)
        text_output.config(state=NORMAL)
        text_output.delete("1.0", END)
        text_output.insert(END, translated)
        text_output.config(state=DISABLED)

        status_label.config(text="✅ Translation complete.")
    except Exception as e:
        status_label.config(text=f"❌ Error: {str(e)}")

# Function: Speak Translated Text
def speak_text():
    try:
        translated_text = text_output.get("1.0", END).strip()
        selected_lang = lang_box.get()
        target_lang = LANGUAGES.get(selected_lang, 'en')

        if not translated_text:
            status_label.config(text="❗ No translated text available to speak.")
            return
        
        tts = gTTS(text=translated_text, lang=target_lang)
        tts.save("translated.mp3")
        if os.name == "nt":
            os.system("start translated.mp3")
        elif os.name == "posix":
            os.system("afplay translated.mp3")  # macOS
        else:
            os.system("mpg123 translated.mp3")  # Linux

        status_label.config(text="🔊 Speaking translation...")
    except Exception as e:
        status_label.config(text=f"❌ Error: {str(e)}")

# Function: Copy Translated Text
def copy_text():
    try:
        translated_text = text_output.get("1.0", END).strip()
        if translated_text:
            pyperclip.copy(translated_text)
            messagebox.showinfo("Copied", "✅ Translated text copied to clipboard!")
        else:
            status_label.config(text="❗ No text to copy.")
    except Exception as e:
        status_label.config(text=f"❌ Copy failed: {str(e)}")

# Function: Clear All Fields
def clear_fields():
    text_input.delete("1.0", END)
    text_output.config(state=NORMAL)
    text_output.delete("1.0", END)
    text_output.config(state=DISABLED)
    status_label.config(text="🧹 Fields cleared.")

# Heading
Label(root, text="🌐 AI LANGUAGE TRANSLATOR", font=("TIMES NEW ROMAN", 18, "bold"), bg="#e0f7fa").pack(pady=10)

# Input text area
Label(root, text="Enter Text:", font=("TIMES NEW ROMAN", 14), bg="#e0f7fa").pack()
text_input = Text(root, height=4, width=60)
text_input.pack(pady=5)

# Language selection dropdown
Label(root, text="Select Target Language:", font=("TIMES NEW ROMAN", 14), bg="#e0f7fa").pack()
lang_box = ttk.Combobox(root, values=list(LANGUAGES.keys()), width=30, state="readonly")
lang_box.set("Urdu")
lang_box.pack(pady=5)

# Buttons: Translate, Speak, Copy & Clear
btn_frame = Frame(root,)
btn_frame.pack(pady=10)

Button(btn_frame, text="Translate", command=translate_text, bg="green", fg="white", width=15).grid(row=0, column=0, padx=5)
Button(btn_frame, text="Speak", command=speak_text, bg="blue", fg="white", width=15).grid(row=0, column=1, padx=5)
Button(btn_frame, text="Copy", command=copy_text, bg="orange", fg="white", width=10).grid(row=0, column=2, padx=5)
Button(btn_frame, text="Clear", command=clear_fields, bg="red", fg="white", width=10).grid(row=0, column=3, padx=5)

# Output text area (read-only)
Label(root, text="Translated Text:", font=("TIMES NEW ROMAN", 14), bg="#e0f7fa").pack()
text_output = Text(root, height=4, width=60, state=DISABLED)
text_output.pack(pady=5)

# Status label
status_label = Label(root, text="", bg="#e0f7fa", fg="blue", font=("TIMES NEW ROMAN", 10, "italic"))
status_label.pack(pady=5)

# Start GUI loop
root.mainloop()
