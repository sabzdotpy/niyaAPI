from django.shortcuts import HttpResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.views import View

import json

from .services import sendToChat
from .gemini import model
from .services import getHistory, setHistory

@method_decorator(csrf_exempt, name="dispatch")
class ChatView(View):
    def post(self, request):
        # chat
        payload = json.loads(request.body);
        message = payload["message"]
        name = payload["name"]
        uid = payload["uid"]

        response = sendToChat(message, name, uid)

        return JsonResponse({
            'message': response
        })

@method_decorator(csrf_exempt, name="dispatch")    
class GeminiResponseView(View):
    def post(self, request):
        # generate_gemini_response
        payload = json.loads(request.body);
        message = payload["message"]
        name = payload["name"]

        query = f'''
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

        User: {message}
        '''

        response = model.generate_content(query)

        return JsonResponse({'message': response.text })
    

@method_decorator(csrf_exempt, name="dispatch")
class DiaryEntryView(View):
    def post(self, request):
        # diary_entry

        payload = json.loads(request.body);
        text = payload["text"]
        uid = payload["uid"]
        name = payload["name"]
        message = payload["message"]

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
        return JsonResponse({'message': "Diary entry added successfully."})
