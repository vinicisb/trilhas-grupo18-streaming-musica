from django.shortcuts import render
from rest_framework import viewsets
from .models import Musica
from rest_framework.response import Response
from django.db.models import F
from rest_framework.decorators import action
from .serializers import MusicaSerializer


class MusicasViewSet(viewsets.ModelViewSet):
    queryset = Musica.objects.all()
    serializer_class = MusicaSerializer
    
    