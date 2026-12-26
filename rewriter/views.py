from django.shortcuts import render
from rest_framework import generics
from .models import Style
from .serializers import StyleSerializer
# Create your views here.

class StyleListView(generics.ListAPIView):
    queryset = Style.objects.filter(is_active=True)
    serializer_class = StyleSerializer
