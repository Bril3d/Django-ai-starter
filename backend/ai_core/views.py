
from django.http import StreamingHttpResponse
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .services import AIService

class ChatView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        messages = request.data.get('messages', [])
        # Basic usage check
        user = request.user
        if not user.is_pro and user.tokens_used > 5000: # Example limit
            return Response({"error": "Free limit exceeded"}, status=status.HTTP_403_FORBIDDEN)
            
        service = AIService()
        # In a real app, track tokens properly via callback or estimation
        user.tokens_used += 10 # dummy increment
        user.save()
        
        return StreamingHttpResponse(
            service.chat_stream(messages),
            content_type='text/plain'
        )

class ImageView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        prompt = request.data.get('prompt')
        size = request.data.get('size', '1024x1024')
        
        user = request.user
        if not user.is_pro and user.images_generated > 5:
            return Response({"error": "Free limit exceeded"}, status=status.HTTP_403_FORBIDDEN)

        service = AIService()
        try:
            url = service.generate_image(prompt, size)
            user.images_generated += 1
            user.save()
            return Response({"url": url})
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
