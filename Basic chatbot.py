#Basic chatbot
def get_response(user_input):
    user_input = user_input.lower()

    # Greeting rules
    if any(word in user_input for word in ["hi", "hello", "hey"]):
        return "Hello! How can I help you?"

    # How are you
    elif "how are you" in user_input:
        return "I'm doing great! Thanks for asking."

    # Name rule
    elif "your name" in user_input:
        return "I'm a rule-based chatbot made in Python."

    # Help rule
    elif "help" in user_input:
        return "Sure! You can ask me about greetings, my name, or say bye."

    # Thank you rule
    elif any(word in user_input for word in ["thanks", "thank you"]):
        return "You're welcome!"

    # Bye rule
    elif any(word in user_input for word in ["bye", "exit", "quit"]):
        return "Goodbye! Have a nice day."

    # Default rule
    else:
        return "Sorry, I don't understand that."


def main():
    print("🤖 Chatbot: Hello! Type 'bye' to exit.")

    while True:
        user_input = input("You: ")

        response = get_response(user_input)
        print("Chatbot:", response)

        if any(word in user_input.lower() for word in ["bye", "exit", "quit"]):
            break


# Run chatbot
main()

