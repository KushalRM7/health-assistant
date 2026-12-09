
import os
import time
import streamlit as st
from google import genai
from dotenv import load_dotenv

# Load local environment variables
load_dotenv()

# Get API key from local .env or Streamlit Cloud Secrets
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    try:
        API_KEY = st.secrets["GEMINI_API_KEY"]
    except Exception:
        API_KEY = None

# Configure Gemini
client = genai.Client(api_key=API_KEY) if API_KEY else None

# Page configuration
st.set_page_config(
    page_title="Healthcare Assistant",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Healthcare Assistant")
st.write("Your AI-powered health information assistant")

if not client:
    st.error("Gemini API key not configured. Please check your settings.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Gemini response function
def get_gemini_response(question):

    prompt = f"""
    You are a helpful Healthcare Assistant.

    Answer clearly in simple language.
    Provide general health education only.
    Do not diagnose diseases or prescribe medicines.
    If uncertain, clearly say so.
    Recommend consulting qualified healthcare professionals.
    For emergencies in India, advise calling 112.

    User question: {question}
    """

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            if response.text:
                return response.text

            return "Sorry, no response was generated."

        except Exception as e:
            error = str(e)

            if ("503" in error or "UNAVAILABLE" in error) and attempt < 2:
                time.sleep(2 ** (attempt + 1))
            else:
                return "Unable to generate a response. Please try again later."

# Sidebar navigation
st.sidebar.title("Healthcare Menu")

page = st.sidebar.radio(
    "Select a Feature",
    ["AI Chatbot", "Symptom Checker", "Health Tips"]
)

# AI Chatbot
if page == "AI Chatbot":

    st.header("💬 AI Healthcare Chatbot")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    with st.form("chat_form", clear_on_submit=True):
        question = st.text_input("Ask your health question")
        send = st.form_submit_button("Send")

    if send and question.strip():

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        if client:
            with st.spinner("Generating answer..."):
                answer = get_gemini_response(question)
        else:
            answer = "Gemini API key is not configured."

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        st.rerun()

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Symptom Checker
elif page == "Symptom Checker":

    st.header("🩺 Symptom Checker")

    symptoms = st.text_input(
        "Enter your symptoms",
        placeholder="Example: fever, headache, cough"
    )

    if st.button("Check Symptoms"):

        if symptoms.strip():
            st.info(
                "Symptoms can have many possible causes. "
                "This basic tool cannot diagnose a medical condition. "
                "Please consult a qualified healthcare professional."
            )
        else:
            st.warning("Please enter your symptoms.")

# Health Tips
elif page == "Health Tips":

    st.header("🌿 Daily Health Tips")

    tips = [
        "Drink enough water throughout the day.",
        "Eat a balanced and nutritious diet.",
        "Exercise regularly.",
        "Get 7–9 hours of sleep.",
        "Wash your hands regularly.",
        "Maintain personal hygiene.",
        "Consult a doctor when you have concerning symptoms."
    ]

    for tip in tips:
        st.success("💚 " + tip)

# Disclaimer
st.divider()

st.caption(
    "Disclaimer: This application provides general health "
    "information only. It does not provide medical diagnoses "
    "or prescriptions. Always consult a qualified healthcare professional."
)
