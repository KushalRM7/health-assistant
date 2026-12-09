
import streamlit as st

st.set_page_config(
    page_title="Healthcare Assistant",
    page_icon="🏥",
    layout="centered"
)

st.title("🏥 Healthcare Assistant")
st.subheader("Welcome to Your Personal Healthcare Support System")

st.write(
    "This application provides basic health information "
    "and general symptom guidance."
)

st.divider()

def chatbot_response(message):
    message = message.lower()

    if any(word in message for word in [
        "chest pain",
        "difficulty breathing",
        "can't breathe",
        "cannot breathe",
        "unconscious",
        "severe bleeding",
        "stroke",
        "poisoning"
    ]):
        return (
            "URGENT: This may be a medical emergency. "
            "Seek immediate medical assistance. In India, call 112."
        )

    elif "hello" in message or "hi" in message:
        return "Hello! Welcome to Healthcare Assistant. How can I help you?"

    elif "fever" in message:
        return (
            "Fever can have many causes. Monitor your temperature, "
            "rest, and consult a doctor if it is severe or persistent."
        )

    elif "headache" in message:
        return (
            "Headaches can have different causes. "
            "Seek medical attention for a sudden severe headache."
        )

    elif "water" in message:
        return "Drink water regularly throughout the day."

    elif "sleep" in message:
        return "Getting sufficient sleep is important for good health."

    elif "health" in message:
        return (
            "Maintain a balanced diet, stay active, "
            "get enough sleep, and consult healthcare professionals when needed."
        )

    elif "cough" in message:
        return (
            "Cough can have several causes. "
            "Consult a doctor if symptoms worsen or persist."
        )

    else:
        return (
            "I cannot provide reliable guidance for that question. "
            "Please consult a qualified healthcare professional."
        )


# Healthcare Chatbot
st.header("💬 Healthcare Chatbot")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for question, answer in st.session_state.chat_history:
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        st.write(answer)

user_message = st.chat_input("Ask your health-related question...")

if user_message:
    response = chatbot_response(user_message)

    st.session_state.chat_history.append(
        (user_message, response)
    )

    st.rerun()

if st.button("Clear Chat"):
    st.session_state.chat_history = []
    st.rerun()


st.divider()

# Symptom Checker
st.header("🩺 Symptom Checker")

symptom = st.text_input(
    "Enter your symptoms",
    placeholder="Example: Fever, headache, cough"
)

if st.button("Check Symptoms"):
    if symptom.strip():

        text = symptom.lower()

        if any(word in text for word in [
            "chest pain",
            "difficulty breathing",
            "can't breathe",
            "cannot breathe",
            "unconscious",
            "severe bleeding",
            "stroke",
            "poisoning"
        ]):
            st.error(
                "URGENT: This may be a medical emergency. "
                "Seek immediate medical assistance. In India, call 112."
            )

        elif "fever" in text:
            st.info(
                "Fever can have many causes. Monitor your temperature "
                "and consult a doctor if severe or persistent."
            )

        elif "headache" in text:
            st.info(
                "Headaches can have different causes. "
                "Seek medical attention for a sudden severe headache."
            )

        elif "cough" in text:
            st.info(
                "Cough can have several causes. "
                "Consult a doctor if symptoms worsen or persist."
            )

        elif "stomach pain" in text:
            st.info(
                "Stomach pain can have many causes. "
                "Seek medical advice if severe or persistent."
            )

        else:
            st.warning(
                "We cannot provide reliable guidance for this symptom. "
                "Please consult a qualified healthcare professional."
            )

    else:
        st.warning("Please enter your symptoms.")


st.divider()

st.subheader("⚕️ Health Tips")

st.markdown("""
- Eat a balanced and nutritious diet.
- Drink enough water.
- Exercise regularly.
- Get sufficient sleep.
- Maintain personal hygiene.
- Consult a doctor when needed.
""")

st.divider()

st.caption(
    "Disclaimer: This educational application does not diagnose "
    "diseases or prescribe treatment. It is not a reliable emergency detector."
)

st.caption("© 2026 Healthcare Assistant")
