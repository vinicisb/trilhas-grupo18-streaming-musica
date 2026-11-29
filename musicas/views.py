from django.shortcuts import render

# Create your views here.
from django.db.models import Sum
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Musica

@api_view(['GET'])
def resumo_catalogo(request):
    total_musicas = Musica.objects.count()
    total_reproducoes = Musica.objects.aggregate(total=Sum('reproducoes'))['total'] or 0

    return Response({
        'total_musicas': total_musicas,
        'total_reproducoes': total_reproducoes,
    })
