
def start_chatbot():

    print("\n================================")
    print("       HEALTHCARE CHATBOT")
    print("================================")

    print("Welcome to Healthcare Assistant!")
    print("Ask your general health questions.")
    print("Type 'exit' to return to main menu.")

    while True:

        question = input("\nYou: ").lower().strip()

        if question == "exit":
            print("Thank you! Take care.")
            break

        elif "fever" in question:
            print("Assistant: Fever can have many causes.")
            print("Rest, drink fluids if appropriate and monitor symptoms.")
            print("Consult a doctor if symptoms are severe or persistent.")

        elif "headache" in question:
            print("Assistant: Headaches can have different causes.")
            print("Rest and stay hydrated if appropriate.")
            print("Seek medical attention for sudden severe headaches.")

        elif "water" in question:
            print("Assistant: Drinking enough water supports normal")
            print("body functions and helps prevent dehydration.")

        elif "sleep" in question:
            print("Assistant: Maintain a regular sleep schedule.")
            print("Avoid screens before bedtime.")

        elif "health tips" in question or "healthy" in question:
            print("Assistant: Follow these healthy habits:")
            print("1. Eat balanced food.")
            print("2. Exercise regularly.")
            print("3. Sleep sufficiently.")
            print("4. Drink enough water.")
            print("5. Have regular health checkups.")

        elif "hello" in question or "hi" in question:
            print("Assistant: Hello! How can I help you?")

        elif any(word in question for word in [
            "chest pain", "difficulty breathing",
            "can't breathe", "unconscious",
            "severe bleeding", "stroke", "poisoning"
        ]):
            print("Assistant: This may be an emergency.")
            print("Seek immediate medical help. In India, call 112.")

        else:
            print("Assistant: I don't have enough information.")
            print("Please consult a qualified healthcare professional.")

        print("\nNote: This chatbot provides general health information,")
        print("not medical diagnosis or treatment.")
