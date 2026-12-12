from django.contrib import admin
from .models import Album, Artista, Musica, Playlist


@admin.register(Artista)
class ArtistaAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "pais", "ativo")
    list_filter = ("ativo", "pais")
    search_fields = ("nome", "pais")
    ordering = ("nome",)
    list_per_page = 25


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "artista", "ano_lancamento", "gravadora")
    list_filter = ("ano_lancamento", "gravadora", "artista")
    search_fields = ("titulo", "gravadora", "artista__nome")
    ordering = ("-ano_lancamento", "titulo")
    list_per_page = 25


@admin.register(Musica)
class MusicaAdmin(admin.ModelAdmin):
    # Colunas exibidas na listagem principal do model no /admin/
    list_display = (
        "id",
        "titulo",
        "artista",
        "album",
        "genero",
        "duracao_seg",
        "reproducoes",
        "lancamento",
        "ativa",
    )

    # Filtros laterais para filtrar rapido por status (ativa), genero, data ou album
    list_filter = ("ativa", "genero", "lancamento", "album")

    # Campos usados na barra de busca do /admin/
    search_fields = ("titulo", "album__artista__nome", "album__titulo", "genero")

    # Mantem a mesma ordenacao na tela do admin
    ordering = ("-id",)

    # Exibe a data de criacao como somente leitura e limita itens por pagina
    readonly_fields = ("criado_em",)
    list_per_page = 25

    @admin.display(description="Artista", ordering="album__artista__nome")
    def artista(self, obj):
        return obj.album.artista.nome


@admin.register(Playlist)
class PlaylistAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "publica", "criada_em")
    list_filter = ("publica", "criada_em")
    search_fields = ("nome", "descricao")
    readonly_fields = ("criada_em",)
    filter_horizontal = ("musicas",)
    ordering = ("-id",)
    list_per_page = 25

