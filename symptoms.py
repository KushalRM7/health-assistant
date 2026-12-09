
def symptom_checker():

    print("\n================================")
    print("       SYMPTOM CHECKER")
    print("================================")

    print("Enter your symptoms below.")
    print("Type 'exit' to return to main menu.")

    while True:

        symptom = input("\nEnter your symptom: ").lower().strip()

        if symptom == "exit":
            print("Returning to main menu...")
            break

        elif any(word in symptom for word in [
            "chest pain", "difficulty breathing",
            "can't breathe", "cannot breathe",
            "unconscious", "severe bleeding",
            "stroke", "poisoning"
        ]):

            print("\nURGENT: This may be a medical emergency.")
            print("Seek immediate medical assistance.")
            print("In India, call 112.")

        elif "fever" in symptom:

            print("\nGeneral guidance:")
            print("Fever can have many causes.")
            print("Rest and drink fluids if appropriate.")
            print("Monitor your temperature.")
            print("Consult a doctor if fever is severe or persistent.")

        elif "headache" in symptom:

            print("\nGeneral guidance:")
            print("Headaches can have different causes.")
            print("Rest and maintain hydration.")
            print("Seek medical attention for sudden severe headaches.")

        elif "cough" in symptom:

            print("\nGeneral guidance:")
            print("Cough can have several causes.")
            print("Rest and maintain hydration.")
            print("Consult a doctor if symptoms worsen or persist.")

        elif "stomach pain" in symptom:

            print("\nGeneral guidance:")
            print("Stomach pain can have many causes.")
            print("Seek medical advice if pain is severe or persistent.")

        else:

            print("\nWe cannot provide reliable guidance for this symptom.")
            print("Please consult a qualified healthcare professional.")

        print("\nDisclaimer:")
        print("This tool does not diagnose diseases or prescribe treatment.")
