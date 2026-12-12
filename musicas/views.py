from django.db.models import F, Sum
from rest_framework import viewsets
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from .models import Musica, Artista, Album, Playlist
from .serializers import MusicaSerializer, ArtistaSerializer, AlbumSerializer, PlaylistSerializer


@api_view(["GET"])
def resumo_catalogo(request):
    total_musicas = Musica.objects.count()
    total_reproducoes = Musica.objects.aggregate(total=Sum("reproducoes"))["total"] or 0

    return Response({
        "total_musicas": total_musicas,
        "total_reproducoes": total_reproducoes,
    })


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
        "criado_em",
    ]

class AlbumViewSet(viewsets.ModelViewSet):
    queryset = Album.objects.all()
    serializer_class = AlbumSerializer

    filterset_fields = {
        "titulo": ["exact", "icontains"],
        "artista": ["exact", "icontains"],
        "ano_lancamento": ["exact", "gte", "lte"],
        "gravadora": ["exact", "icontains"],
    }

    search_fields = [
        "titulo",
        "artista",
        "gravadora",
    ]

    ordering_fields = [
        "id",
        "titulo",
        "artista",
        "ano_lancamento",
        "gravadora",
        "criado_em",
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
        "criado_em",
    ]