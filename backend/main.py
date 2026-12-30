from chatbot import get_response

while True:

    message = input("You: ")

    if message.lower().strip() == "exit":
        print("Chatbot: Goodbye!")
        break

    response = get_response(message)

    print("Chatbot:", response)