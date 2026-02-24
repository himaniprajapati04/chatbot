# Simple Rule-Based Chatbot

print("🤖 Hello! I am your chatbot.")
print("Type 'exit' to stop the chat.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "hello":
        print("Bot: Hi there! 👋")

    elif user_input == "how are you":
        print("Bot: I'm just a program, but I'm doing great!")

    elif user_input == "what is your name":
        print("Bot: I am a simple rule-based chatbot.")

    elif user_input == "bye":
        print("Bot: Goodbye! Have a nice day 😊")
        break

    elif user_input == "exit":
        print("Bot: Chat ended.")
        break

    else:
        print("Bot: Sorry, I don't understand that.")