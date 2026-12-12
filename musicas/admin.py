from django.contrib import admin
from .models import Album, Artista, Musica, Playlist


# Configura como o cadastro de Artistas aparece no painel /admin/
@admin.register(Artista)
class ArtistaAdmin(admin.ModelAdmin):
    # Colunas mostradas na tabela do painel
    list_display = ("id", "nome", "pais", "ativo")
    # Filtros na barra lateral direita
    list_filter = ("ativo", "pais")
    # Campos pesquisaveis na barra de busca
    search_fields = ("nome", "pais")
    # Ordem alfabetica pelo nome
    ordering = ("nome",)
    # Mostra ate 25 artistas por pagina
    list_per_page = 25


# Configura como o cadastro de Albuns aparece no painel /admin/
@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "artista", "ano_lancamento", "gravadora")
    list_filter = ("ano_lancamento", "gravadora", "artista")
    # artista__nome permite buscar pelo nome do artista ligado ao album
    search_fields = ("titulo", "gravadora", "artista__nome")
    ordering = ("-ano_lancamento", "titulo")
    list_per_page = 25


# Configura como o cadastro de Musicas aparece no painel /admin/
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

    # Campos usados na barra de busca do /admin/ (busca tambem pelo nome do artista e do album)
    search_fields = ("titulo", "album__artista__nome", "album__titulo", "genero")

    # Mantem a mesma ordenacao na tela do admin
    ordering = ("-id",)

    # Exibe a data de criacao como somente leitura e limita itens por pagina
    readonly_fields = ("criado_em",)
    list_per_page = 25

    # Puxa o nome do artista atraves do album para exibir na coluna "Artista"
    @admin.display(description="Artista", ordering="album__artista__nome")
    def artista(self, obj):
        return obj.album.artista.nome


# Configura como o cadastro de Playlists aparece no painel /admin/
@admin.register(Playlist)
class PlaylistAdmin(admin.ModelAdmin):
    list_display = ("id", "nome", "publica", "criada_em")
    list_filter = ("publica", "criada_em")
    search_fields = ("nome", "descricao")
    # Mostra a data de criacao apenas para leitura
    readonly_fields = ("criada_em",)
    # Deixa mais facil escolher varias musicas com duas caixas lado a lado
    filter_horizontal = ("musicas",)
    ordering = ("-id",)
    list_per_page = 25

