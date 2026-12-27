from django.shortcuts import render
from rest_framework import generics
from .models import Style, Rewrite
from .serializers import StyleSerializer, RewriteSerializer
from .services import rewrite_text
# Create your views here.

class StyleListView(generics.ListAPIView):
    queryset = Style.objects.filter(is_active=True)
    serializer_class = StyleSerializer

class RewriteCreateView(generics.CreateAPIView):
    serializer_class = RewriteSerializer

    def perform_create(self, serializer):
        data = serializer.validated_data
        result = rewrite_text(data['original_text'], data['style'])
        serializer.save(result_text=result)
