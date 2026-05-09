import re
from datetime import datetime

def chatbot_response(user_input):
    user_input = user_input.lower()

    # Greetings
    if re.search(r"\b(hi|hello|hey)\b", user_input):
        return "Hello! How can I assist you?"

    # Asking about chatbot
    elif "your name" in user_input:
        return "I am a simple rule-based chatbot."

    # How are you
    elif "how are you" in user_input:
        return "I'm just a program, but I'm doing well!"

    # Time query
    elif "time" in user_input:
        return "Current time is: " + datetime.now().strftime("%H:%M:%S")

    # Help
    elif "help" in user_input:
        return "You can ask me about time, greetings, or general questions."

    # Exit
    elif re.search(r"\b(bye|exit|quit)\b", user_input):
        return "Goodbye! Have a great day!"

    # Default response
    else:
        return "Sorry, I didn't understand that."


# Main chatbot loop
print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    user_input = input("You: ")
    response = chatbot_response(user_input)
    print("Chatbot:", response)

    if re.search(r"\b(bye|exit|quit)\b", user_input.lower()):
        break

