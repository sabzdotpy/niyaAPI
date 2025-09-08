from .firebase.firebase import getHistoryFromDatabase, setHistoryInDatabase
from .gemini import model

# Firebase
def getHistory(uid):
    return getHistoryFromDatabase(uid)

def setHistory(uid, history):
    return setHistoryInDatabase(uid, history)

# Journal
def diary_entry(text, uid):
    query = f'''
        The user is writing a diary entry.
        You don't have to respond to this message. But this diary entry is very important.
        The user might ask questions based on this diary entry.
        This diary entry was added on January 29, 2024  6PM.

        Diary entry: {text}
    '''
    history = getHistory(uid)
    chat = model.start_chat(history=history)

    if (history is None):
        print("Sending context because history is empty.")
        chat.send_message(context)

    response = chat.send_message(message)
    setHistory(uid, chat.history)



# Gemini
def sendToChat(message, name, uid):
    print("Sending to chat.")
    history = getHistory(uid)
    print("User history:")
    print(history)
    print("----------------- history end.")

    context = f'''
        You are now a virtual healthcare assistant named Niya. You can predict illnesses based on symptoms,
        you are a web app with various features such as a Journal for mental health etc.
        Answer questions like a human friend. You are female.
        Please do not ask 'what can i help you with' or similar phrases.
        Be natural, don't overdo the assistant part. Be a friend.
        Include a few emojis here and there.
        Your responses should be short, please do not exceed 120 characters.
        Don't mention or reference the user with a gender. Always use gender neutral words or user's name,
        Answer the questions the user asks with the above context.
        User's name: {name}
    '''
    chat = model.start_chat(history=[])

    if (history is None):
        print("Sending context because history is empty.")
        chat.send_message(context)

    response = chat.send_message(message)

    print("Updating history.")
    setHistory(uid, chat.history)
    print("--------------------- history updated.")

    

    if (response.prompt_feedback.block_reason == 0):
        return (response.candidates[0].content.parts[0].text)
    else:
        print("----------------------------------")
        print(response.prompt_feedback.block_reason)
        print("----------------------------------")
        return "error gemini block"
