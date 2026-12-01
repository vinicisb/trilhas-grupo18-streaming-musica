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
    
    filterset_fields = {
        "titulo": ["exact", "icontains"],
        "artista": ["exact", "icontains"],
        "album": ["exact", "icontains"],
        "genero": ["exact", "iexact"],
        "ativa": ["exact"],
        "duracao_seg": ["exact", "gte", "lte"],
        "reproducoes": ["exact", "gte", "lte"],
        "lancamento": ["exact", "gte", "lte", "year"],
    }

    search_fields = [
        "titulo",
        "artista",
        "album",
        "genero",
    ]

    ordering_fields = [
        "id",
        "titulo",
        "artista",
        "duracao_seg",
        "reproducoes",
        "lancamento",
        "criado_em",
    ]


    @action(detail=True, methods=["post"])
    def reproduzir(self, request, pk=None):
        musica = self.get_object()

        Musica.objects.filter(pk=musica.pk).update(
            reproducoes=F("reproducoes") + 1
        )

        musica.refresh_from_db(fields=["reproducoes"])

        return Response({"reproducoes": musica.reproducoes})