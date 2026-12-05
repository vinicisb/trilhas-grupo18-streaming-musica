from django.contrib import admin
from .models import Musica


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

    # Filtros laterais para filtrar rapido por status (ativa), genero ou data
    list_filter = ("ativa", "genero", "lancamento")

    # Campos usados na barra de busca do /admin/
    search_fields = ("titulo", "artista", "album", "genero")

    # Mantem a mesma ordenacao na tela do admin
    ordering = ("-id",)

    # Exibe a data de criacao como somente leitura e limita itens por pagina
    readonly_fields = ("criado_em",)
    list_per_page = 25
