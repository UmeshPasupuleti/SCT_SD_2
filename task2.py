import streamlit as st
import random

st.set_page_config(page_title="Guess the Number", page_icon="🎯")

st.title("Random Number Guessing Game")

st.write("I'm thinking of a number between **1 and 100**. Can you guess it?")

# Generate the random number only once
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)

# User input
guess = st.number_input(
    "Enter your guess:",
    min_value=1,
    max_value=100,
    step=1
)

# Check button
if st.button("Check Guess"):
    if guess < st.session_state.number:
        st.warning("📉 Too Low! Try Again.")
    elif guess > st.session_state.number:
        st.warning("📈 Too High! Try Again.")
    else:
        st.success(f"🎉 Correct! The number was {st.session_state.number}.")
        st.balloons()

# New Game button
if st.button("🔄 New Game"):
    st.session_state.number = random.randint(1, 100)
    st.success("A new random number has been generated!")