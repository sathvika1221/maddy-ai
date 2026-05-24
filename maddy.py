import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv(dotenv_path=".env")

api_key = os.getenv("GROQ_API_KEY")
print(api_key)

client = Groq(api_key=api_key)

# Page title
st.title("🤖 Maddy AI")

st.write("Hi! I'm Maddy 😊")

# User input
question = st.text_input("Talk to Maddy")

# Button
if st.button("Send"):

    prompt = f"""
    You are Maddy, a friendly and smart AI assistant.

    Personality:
    - Friendly
    - Helpful
    - Motivating
    - Easy to understand

    User says:
    {question}
    """

    with st.spinner("Maddy is thinking..."):

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        answer = response.choices[0].message.content

    st.success("Maddy says:")
    st.write(answer)