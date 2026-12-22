from django import forms
from django_filters import rest_framework as filters
from django.db.models import F, Sum
from rest_framework import viewsets
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from .models import Musica, Artista, Album, Playlist
from .serializers import MusicaSerializer, ArtistaSerializer, AlbumSerializer, PlaylistSerializer


@api_view(["GET"])
def resumo_catalogo(request):
    total_artistas = Artista.objects.count()
    total_albuns = Album.objects.count()
    total_musicas = Musica.objects.count()
    total_playlists = Playlist.objects.count()
    total_reproducoes = Musica.objects.aggregate(total=Sum("reproducoes"))["total"] or 0

    return Response({
        "total_artistas": total_artistas,
        "total_albuns": total_albuns,
        "total_musicas": total_musicas,
        "total_playlists": total_playlists,
        "total_reproducoes": total_reproducoes,
    })

class AnoFilter(filters.Filter):
    field_class = forms.IntegerField

class MusicaFilter(filters.FilterSet):
    lancamento__year = AnoFilter(
        field_name="lancamento", lookup_expr="year",
        min_value=1, max_value=9999,
    )

    class Meta:
        model = Musica
        fields = {
            "titulo": ["exact", "icontains"],
            "album": ["exact"],
            "album__artista": ["exact"],
            "genero": ["exact", "iexact"],
            "ativa": ["exact"],
            "duracao_seg": ["exact", "gte", "lte"],
            "reproducoes": ["exact", "gte", "lte"],
            "lancamento": ["exact", "gte", "lte"],
        }

class MusicasViewSet(viewsets.ModelViewSet):
    queryset = Musica.objects.all()
    serializer_class = MusicaSerializer

    filterset_class = MusicaFilter

    search_fields = [
        "titulo",
        "album__artista__nome",
        "album__titulo",
        "genero",
    ]

    ordering_fields = [
        "id",
        "titulo",
        "album__titulo",
        "album__artista__nome",
        "duracao_seg",
        "reproducoes",
        "lancamento",
        "criado_em",
    ]

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.action == "list":
            artista = self.request.query_params.get("artista", "").strip()
            if artista:
                return queryset.filter(album__artista__nome__iexact=artista)
        return queryset

    @action(detail=True, methods=["post"])
    def reproduzir(self, request, pk=None):
        musica = self.get_object()

        Musica.objects.filter(pk=musica.pk).update(
            reproducoes=F("reproducoes") + 1
        )

        musica.refresh_from_db(fields=["reproducoes"])

        return Response({"reproducoes": musica.reproducoes})


class ArtistaViewSet(viewsets.ModelViewSet):
    queryset = Artista.objects.all()
    serializer_class = ArtistaSerializer

    filterset_fields = {
        "nome": ["exact", "icontains"],
        "pais": ["exact", "icontains"],
        "ativo": ["exact"],
        "biografia": ["exact", "icontains"],
    }

    search_fields = [
        "nome",
        "pais",
        "biografia",
    ]

    ordering_fields = [
        "id",
        "nome",
        "ativo",
        "pais",
    ]

class AlbumViewSet(viewsets.ModelViewSet):
    queryset = Album.objects.all()
    serializer_class = AlbumSerializer

    filterset_fields = {
        "titulo": ["exact", "icontains"],
        "artista": ["exact"],
        "ano_lancamento": ["exact", "gte", "lte"],
        "gravadora": ["exact", "icontains"],
    }

    search_fields = [
        "titulo",
        "artista__nome",
        "gravadora",
    ]

    ordering_fields = [
        "id",
        "titulo",
        "artista",
        "ano_lancamento",
        "gravadora",
    ]

class PlaylistViewSet(viewsets.ModelViewSet):
    queryset = Playlist.objects.all()
    serializer_class = PlaylistSerializer

    filterset_fields = {
        "nome": ["exact", "icontains"],
        "descricao": ["exact", "icontains"],
        "publica": ["exact"],
        "musicas": ["exact"],
    }

    search_fields = [
        "nome",
        "descricao",
    ]

    ordering_fields = [
        "id",
        "nome",
        "publica",
        "criada_em",
    ]
