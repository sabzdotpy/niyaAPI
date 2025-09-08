from django.urls import path

from .views import ChatView, GeminiResponseView, DiaryEntryView


urlpatterns = [
    path("chat/", ChatView.as_view(), name="chat" ),
    path("generate_gemini_response/", GeminiResponseView.as_view(), name="generate_gemini_response"),
    path("diary_entry/", DiaryEntryView.as_view(), name="diary_entry"),
]