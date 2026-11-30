
import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Page configuration
st.set_page_config(
    page_title="StudyMate AI",
    page_icon="🎓",
    layout="wide"
)

# Application heading
st.title("🎓 StudyMate AI")
st.subheader("Your AI-powered learning companion")
st.write("Learn smarter. Study better. Achieve more!")

st.divider()

# Check API key
if not api_key:
    st.error("API key not found. Please check your .env file.")
    st.stop()

# Connect Gemini
client = genai.Client(
    api_key=api_key,
    http_options={"timeout": 120000}
)

# Store answer
if "answer" not in st.session_state:
    st.session_state.answer = ""

# Question input
question = st.text_area(
    "Type your question here...",
    placeholder="Example: What is Artificial Intelligence?",
    height=120
)

# Ask button
if st.button("🎓 Ask StudyMate AI", type="primary"):

    if question.strip():

        with st.spinner("StudyMate AI is thinking..."):

            try:
                response = client.models.generate_content(
                    model="gemini-3.6-flash",
                    contents=f"""
                    You are StudyMate AI, a friendly academic tutor.

                    Explain concepts in simple language.
                    Give clear examples.
                    Use step-by-step explanations when needed.
                    Help students understand their subjects.

                    Student question: {question}
                    """
                )

                if response.text:
                    st.session_state.answer = response.text
                else:
                    st.warning("No answer received. Please try again.")

            except Exception as e:
                st.error(f"Gemini API Error: {e}")

    else:
        st.warning("Please enter a question first.")

# Display answer
st.divider()
st.subheader("📚 AI Answer")

if st.session_state.answer:
    st.markdown(st.session_state.answer)
else:
    st.info("Your generated answer will appear here.")
