#CHATBOT 
print("hello!Welcome to N Chatbot.")
print("Type 'bye' to exit.")

responses= {
    "hello": "hiie! I am here for your help.Tell me your problem.",
    "how are you?": "I am so good here. What about you?.",
    "tell me your name": "my name is Nbot.your chat assistant"
}


def responseofbot (userquestion):
    userquestion= userquestion.lower()
    for eachkey in responses:
        if eachkey in userquestion:
            return responses [eachkey]

            return ("I am unable to answer that for now. I am still learning.")

while True:
    userinput= input("Please ask your question: ")

    if userinput.lower() == "bye":
        print("Goodbye!")
        break
     
    reply = responseofbot(userinput)
    print("botresponse:",reply)
