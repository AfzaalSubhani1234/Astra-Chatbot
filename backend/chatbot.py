def get_response(message):
    
    message=message.lower().strip()
    if 'python' in message:
       return "Python is a programming language."
    
    elif 'java' in message:
        return "java is a programming language."
    
    elif 'c++' in message:
           return "c++ is a programming language."

    else:
        return "Sorry, I don't know that yet."
     
     
     

