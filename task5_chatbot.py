# Task 5: Rule-Based AI Chatbot (if-elif, no ML)
print("AI Chatbot started. Type 'bye' to exit.\n")

while True:
    user = input("You: ").lower().strip()

    if user in ("hello", "hi", "hey"):
        print("Bot: Hello! Welcome.")
    elif user == "how are you":
        print("Bot: I'm fine.")
    elif user == "what is your name":
        print("Bot: I am a simple rule-based AI chatbot.")
    elif user == "what is ai":
        print("Bot: AI is the ability of machines to perform tasks that need human intelligence.")
    elif user == "what can you do":
        print("Bot: I can answer a few basic questions using rules.")
    elif user in ("thanks", "thank you"):
        print("Bot: You're welcome!")
    elif user == "bye":
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: Sorry, I don't understand that.")
