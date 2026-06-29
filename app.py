from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("API_KEY")
import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="AI Content Generator", page_icon="✨")
st.title("✨ AI Content Generator")
st.write("Generate blog posts, captions, emails, and more using AI!")
st.sidebar.header("Settings")
api_key = st.sidebar.text_input(
    "Enter your Gemini API Key",
    type="password",
    placeholder="AIzaSy..."
)

st.subheader("Fill in the details")

topic = st.text_area(
    "Topic",
    placeholder="e.g. Benefits of drinking water daily"
)

content_type = st.selectbox(
    "Content Type",
    ["Blog Post","Social Media Caption","Email","Product Description" ]
)

tone = st.selectbox(
    "Tone",
    ["Professional","Casual","Funny","Inspiring","Persuasive"]
)

length = st.selectbox(
    "Length",
    ["Short (~100 words)","Medium (~250 words)","Long (~500 words)" ]
)

audience = st.text_input(
    "Target Audience (optional)",
    placeholder="e.g. students, entrepreneurs"
)

keywords = st.text_input(
    "Keywords (optional)",
    placeholder="e.g. health, fitness, wellness"
)

if st.button("Generate Content"):

    if not topic:
        st.error("Please enter a topic!")

    elif not api_key:
        st.error("Please enter your Gemini API Key!")

    else:

        prompt = f"""
Write a {content_type} about: {topic}

Tone: {tone}
Length: {length}
"""

        if audience:
            prompt += f"\nTarget Audience: {audience}"

        if keywords:
            prompt += f"\nKeywords to include: {keywords}"

        prompt += "\n\nWrite only the content. Make it engaging and ready to use."

        try:
            with st.spinner("Generating your content..."):

                # Configure Gemini
                genai.configure(api_key=api_key)

                # Load model
                model = genai.GenerativeModel("gemini-2.5-flash")

                # Generate content
                response = model.generate_content(prompt)

                generated_text = response.text

            st.subheader("Generated Content")
            st.write(generated_text)

            word_count = len(generated_text.split())
            char_count = len(generated_text)

            st.info(
                f"📝 Words: {word_count} | 🔤 Characters: {char_count}"
            )

            st.code(generated_text)

            st.caption(
                "👆 Click the copy icon to copy the generated content."
            )

        except Exception as e:
            st.error(f"Error: {e}")