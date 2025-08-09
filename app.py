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

