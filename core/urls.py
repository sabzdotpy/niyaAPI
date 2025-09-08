from django.urls import path

from .views import ChatView, DiaryResponseView


urlpatterns = [
    path("chat/", ChatView.as_view(), name="chat" ),
    path("generate_gemini_response/", DiaryResponseView.as_view(), name="diary_response")
]