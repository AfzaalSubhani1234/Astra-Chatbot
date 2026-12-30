import json

def get_response(message):
    message = message.strip().lower()

    with open("knowledge_base.json", "r") as file:
        knowledge_base = json.load(file)

    for language, information in knowledge_base.items():

        if language == message:
            return information["description"]

    return "Sorry, I don't know this programming language yet."

                   


     
     

