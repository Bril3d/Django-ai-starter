
from django.urls import path
from .views import ChatView, ImageView

urlpatterns = [
    path('chat/', ChatView.as_view(), name='chat'),
    path('image/', ImageView.as_view(), name='image'),
]
