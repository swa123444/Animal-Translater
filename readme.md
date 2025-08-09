<img width="3188" height="1202" alt="frame (3)" src="https://github.com/user-attachments/assets/517ad8e9-ad22-457d-9538-a9e62d137cd7" />


# animal translator 🎯
### Team Name: [swathibetsa]
### Team Members
- Team Lead: [swathi p] - kalloppara
- Member 2: [betsa varghese] - kalloppara
### Project Description
🐾 Animal Translator
Turn your everyday sentences into adorable animal language! Choose from dog, cat, chicken, or frog—see your words transformed into barks, meows, clucks, or croaks, and hear the sound too. A fun and quirky microSaaS app built for smiles. 🎶🐶🐱🐔🐸

### The Problem (that doesn't exist)
Translating human language into animal language

### The Solution (that nobody asked for)
Translation

## Technical Details
### Technologies/Components Used
For Software:
Python



### Implementation

###source code
import streamlit as st
import random
import pygame
import time
import os

# Start pygame sound system
pygame.mixer.init()

# Animal language dictionary
animal_sounds = {
    "Dog": ["woof", "bark", "ruff", "grrr"],
    "Cat": ["meow", "purr", "hiss", "mrrrow"],
    "Chicken": ["cluck", "bawk", "bok", "squawk"],
    "Frog": ["ribbit", "croak", "gribbit", "brup"]
}

# Link each animal to its sound file
audio_files = {
    "Dog": "sounds/dog.mp3",
    "Cat": "sounds/cat.mp3",
    "Chicken": "sounds/chicken.mp3",
    "Frog": "sounds/frog.mp3"
}

# Translate sentence into animal gibberish
def translate(text, animal):
    sounds = animal_sounds.get(animal, [])
    return ' '.join(random.choice(sounds) for _ in text.split())

# Play the animal sound
def play_sound(animal):
    file_path = audio_files.get(animal)
    if file_path and os.path.exists(file_path):
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        time.sleep(2)
        pygame.mixer.music.stop()

# Build the Streamlit app
st.set_page_config(page_title="Animal Translator", page_icon="🐾")
st.title("🐾 Animal Translator")
st.write("Convert your sentence into animal language and hear it too!")

sentence = st.text_input("Enter a sentence:")
animal = st.selectbox("Choose an animal:", list(animal_sounds.keys()))

if st.button("Translate"):
    if sentence:
        translation = translate(sentence, animal)
        st.success(f"{animal} says: {translation}")
        play_sound(animal)
    else:
        st.warning("Please enter a sentence.")


### Project Documentation ui_app.py
For Software:
import streamlit as st
from app import translate, play_sound, animal_sounds  # Import from your original file

# --- Streamlit UI with cute styling ---
st.set_page_config(page_title="Cute Animal Translator", page_icon="🐾", layout="wide")

# Custom CSS with cute background patterns
st.markdown("""
    <style>
        .stApp {
            background-color: #1a1a1a;
            background-image: url("data:image/svg+xml,%3Csvg width='70' height='70' viewBox='0 0 70 70' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='%23ff66b2' fill-opacity='0.1' fill-rule='evenodd'%3E%3Cpath d='M35 35c-9.94 0-18 8.06-18 18 0 9.94 8.06 18 18 18 9.94 0 18-8.06 18-18 0-9.94-8.06-18-18-18zm0 32c-7.73 0-14-6.27-14-14s6.27-14 14-14 14 6.27 14 14-6.27 14-14 14z'/%3E%3Cpath d='M35 21c-9.94 0-18 8.06-18 18 0 9.94 8.06 18 18 18 9.94 0 18-8.06 18-18 0-9.94-8.06-18-18-18zm0 32c-7.73 0-14-6.27-14-14s6.27-14 14-14 14 6.27 14 14-6.27 14-14 14z'/%3E%3C/g%3E%3C/svg%3E");
            background-attachment: fixed;
        }
        .main-header {
            font-family: 'Comic Sans MS', cursive;
            background: linear-gradient(45deg, #ff66b2, #ff1a75);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-align: center;
            padding: 2rem;
            text-shadow: 2px 2px 4px rgba(255,102,178,0.3);
        }
        .animal-container {
            position: relative;
            background-color: rgba(45, 45, 45, 0.85);
            border-radius: 15px;
            padding: 20px;
            margin: 10px;
            backdrop-filter: blur(5px);
            border: 1px solid #ff66b2;
            box-shadow: 0 4px 8px rgba(255,102,178,0.3);
        }
        .bg-pattern {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            opacity: 0.1;
            z-index: -1;
            background-size: cover;
            transition: background-image 0.5s ease-in-out;
        }
        .animal-icon {
            width: 80px;
            height: 80px;
            margin: 0 auto;
            display: block;
            filter: drop-shadow(0 0 5px rgba(255,102,178,0.5));
        }
        .animal-image {
            border-radius: 15px;
            box-shadow: 0 4px 8px rgba(255,102,178,0.3);
            transition: transform 0.3s;
        }
        .animal-image:hover {
            transform: scale(1.05);
        }
        /* Override Streamlit's default styles */
        .stTextInput > div > div > input {
            background-color: #2d2d2d;
            color: #ff99cc;
            border: 1px solid #ff66b2;
        }
        .stSelectbox > div > div > div {
            background-color: #2d2d2d;
            color: #ff99cc;
        }
        .stButton > button {
            background: linear-gradient(45deg, #ff66b2, #ff1a75);
            color: white;
            border: none;
            font-weight: bold;
        }
        .stButton > button:hover {
            background: linear-gradient(45deg, #ff1a75, #ff66b2);
            transform: scale(1.02);
        }
        div[data-testid="stMarkdownContainer"] {
            color: #ff99cc;
        }
        div.stSelectbox > div[data-baseweb="select"] > div {
            background-color: #2d2d2d;
            border: 1px solid #ff66b2;
        }
        div.stSelectbox > div[data-baseweb="select"] > div > div {
            color: #ff99cc;
        }
    </style>
""", unsafe_allow_html=True)

# Header with bold design
st.markdown("""
    <h1 class='main-header' style='
        font-family: Arial, sans-serif;
        font-weight: 900;
        font-size: 3.5rem;
        letter-spacing: 2px;
    '>
        🐾 ANIMAL TRANSLATOR 🐾
    </h1>
    <p style='text-align: center; font-size: 20px; color: #ff6b9b;'>
        Transform your words into animal sounds!
    </p>
""", unsafe_allow_html=True)

# Background patterns for each animal
animal_backgrounds = {
    "Cat": """
        background-image: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='%23ff66b2' fill-opacity='0.1' fill-rule='evenodd'%3E%3Cpath d='M30 30c-2.5 0-4.5 2-4.5 4.5s2 4.5 4.5 4.5 4.5-2 4.5-4.5-2-4.5-4.5-4.5zm15-15c-2.5 0-4.5 2-4.5 4.5s2 4.5 4.5 4.5 4.5-2 4.5-4.5-2-4.5-4.5-4.5z'/%3E%3C/g%3E%3C/svg%3E");
    """,
    "Dog": """
        background-image: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='%23ff66b2' fill-opacity='0.1' fill-rule='evenodd'%3E%3Cpath d='M30 30l15-15L30 0 15 15zm0 0l-15 15L30 60l15-15z'/%3E%3C/g%3E%3C/svg%3E");
    """,
    "Chicken": """
        background-image: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='%23ff66b2' fill-opacity='0.1' fill-rule='evenodd'%3E%3Cpath d='M30 30c-8.284 0-15 6.716-15 15 0 8.284 6.716 15 15 15 8.284 0 15-6.716 15-15 0-8.284-6.716-15-15-15z'/%3E%3C/g%3E%3C/svg%3E");
    """,
    "Frog": """
        background-image: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='%23ff66b2' fill-opacity='0.1' fill-rule='evenodd'%3E%3Cpath d='M30 30l-15 15h30z'/%3E%3C/g%3E%3C/svg%3E");
    """
}

# Create columns for better layout
col1, col2 = st.columns([1, 1])

with col1:
    # Animal selection with cute styling
    st.markdown("<div class='animal-container'>", unsafe_allow_html=True)
    animal = st.selectbox("🎀 Choose your furry friend:", list(animal_sounds.keys()))
    
    # Display corresponding animal emoji and description with cute styling
    animal_emojis = {
        "Cat": "🐱 Meow! I'm a cute kitty!",
        "Dog": "🐶 Woof! I'm a playful puppy!",
        "Chicken": "🐔 Cluck! I'm a happy hen!",
        "Frog": "🐸 Ribbit! I'm a friendly frog!"
    }
    
    # Update background pattern based on selected animal
    st.markdown(f"""
        <style>
            .bg-pattern {{
                {animal_backgrounds.get(animal, "")}
            }}
        </style>
        <div class='bg-pattern'></div>
        <div style='text-align: center;'>
            <div class='animal-icon'>{animal_emojis.get(animal, '🦄').split()[0]}</div>
            <h2 style='background: linear-gradient(45deg, #ff66b2, #ff1a75); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>
                {animal_emojis.get(animal, '🦄')}
            </h2>
        </div>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    # Input section with pinkish-black styling and cute background
    st.markdown("<div class='animal-container'>", unsafe_allow_html=True)
    sentence = st.text_input("✨ Write something sweet:", placeholder="Type your message here...")
    
    # Cute translate button
    if st.button("🎀 Translate with Love 🎀", use_container_width=True):
        if sentence:
            translation = translate(sentence, animal)
            st.markdown(f"""
                <div class='animal-container' style='margin-top: 20px;'>
                    <div class='animal-icon' style='margin-bottom: 10px;'>{animal_emojis.get(animal, '🦄').split()[0]}</div>
                    <h3 style='background: linear-gradient(45deg, #ff66b2, #ff1a75); -webkit-background-clip: text; -webkit-text-fill-color: transparent; text-align: center;'>
                        ✨ {animal}'s Message ✨
                    </h3>
                    <p style='text-align: center; font-size: 20px; color: #ff99cc;'>{translation}</p>
                </div>
            """, unsafe_allow_html=True)
            play_sound(animal)
        else:
            st.markdown("""
                <div style='text-align: center;'>
                    <p style='background: linear-gradient(45deg, #ff66b2, #ff1a75); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>
                        Please write something for your animal friend! 🎀
                    </p>
                </div>
            """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# Cute footer with sparkles and gradient
st.markdown("""
    <div style='text-align: center; margin-top: 50px; padding: 20px;'>
        <p style='background: linear-gradient(45deg, #ff66b2, #ff1a75); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size: 16px;'>
            ✨ Made with lots of love and sparkles! ✨
        </p>
        <p style='color: #ff99cc; font-size: 14px;'>
            🌟 Bringing joy to our animal friends! 🌟
        </p>
    </div>
""", unsafe_allow_html=True)



---
Made with ❤️ at TinkerHub Useless Projects 

![Static Badge](https://img.shields.io/badge/TinkerHub-24?color=%23000000&link=https%3A%2F%2Fwww.tinkerhub.org%2F)
![Static Badge](https://img.shields.io/badge/UselessProjects--25-25?link=https%3A%2F%2Fwww.tinkerhub.org%2Fevents%2FQ2Q1TQKX6Q%2FUseless%2520Projects)


