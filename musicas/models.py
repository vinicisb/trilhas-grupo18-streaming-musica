from django.db import models


# Modelo de Artista: guarda cada cantor ou banda sem repetir o nome
class Artista(models.Model):
    # unique=True impede cadastrar dois artistas com o mesmo nome
    nome = models.CharField(
        max_length=120,
        unique=True,
        help_text="Nome do artista ou banda",
    )
    pais = models.CharField(
        max_length=50,
        help_text="Pais de origem do artista",
    )
    # blank=True e default="" deixam a biografia opcional
    biografia = models.TextField(
        blank=True,
        default="",
        help_text="Biografia resumida do artista (opcional)",
    )
    ativo = models.BooleanField(
        default=True,
        help_text="Indica se o artista esta ativo no catalogo",
    )

    class Meta:
        # Ordena os artistas em ordem alfabetica por padrao
        ordering = ["nome"]
        verbose_name = "Artista"
        verbose_name_plural = "Artistas"

    def __str__(self):
        # Mostra o nome do artista no painel Admin e no terminal
        return self.nome


# Modelo de Album: cada album pertence a um Artista (relacao 1 para N)
class Album(models.Model):
    titulo = models.CharField(
        max_length=150,
        help_text="Titulo do album",
    )
    ano_lancamento = models.PositiveIntegerField(
        help_text="Ano de lancamento do album",
    )
    gravadora = models.CharField(
        max_length=80,
        help_text="Nome da gravadora",
    )
    capa_url = models.URLField(
        blank=True,
        default="",
        help_text="URL da imagem de capa do album (opcional)",
    )
    # ForeignKey liga este album a um Artista
    # PROTECT impede apagar um artista que ainda tenha albuns cadastrados
    # related_name="albuns" permite buscar artista.albuns.all()
    artista = models.ForeignKey(
        Artista,
        on_delete=models.PROTECT,
        related_name="albuns",
        help_text="Artista principal do album",
    )

    class Meta:
        # Ordena do ano mais recente para o mais antigo e depois por titulo
        ordering = ["-ano_lancamento", "titulo"]
        # Garante no banco que o mesmo artista nao tenha dois albuns com o mesmo titulo
        constraints = [
            models.UniqueConstraint(
                fields=["artista", "titulo"],
                name="unique_album_por_artista",
            )
        ]
        verbose_name = "Album"
        verbose_name_plural = "Albuns"

    def __str__(self):
        # Exibe "Titulo - Nome do Artista" no Admin
        return f"{self.titulo} - {self.artista.nome}"


# Modelo principal de Musica: agora ligada a um Album (e pelo album chega no Artista)
class Musica(models.Model):
    # Campos de texto e ligacao (chave estrangeira) com Album
    titulo = models.CharField(
        max_length=150,
        help_text="Nome da musica",
    )
    # ForeignKey liga a musica ao Album; PROTECT impede apagar album com musicas
    album = models.ForeignKey(
        Album,
        on_delete=models.PROTECT,
        related_name="musicas",
        help_text="Album ao qual a musica pertence",
    )
    genero = models.CharField(
        max_length=80,
        help_text="Genero musical",
    )

    # Campos numericos: duracao em segundos e contador de reproducoes
    # PositiveIntegerField garante que nao haja valores negativos no banco
    duracao_seg = models.PositiveIntegerField(
        help_text="Duracao da musica em segundos",
    )
    reproducoes = models.PositiveIntegerField(
        default=0,
        help_text="Quantidade de reproducoes (comeca em 0)",
    )

    # Campo de data: lancamento pode ficar vazio se nao informado
    lancamento = models.DateField(
        null=True,
        blank=True,
        help_text="Data de lancamento da musica",
    )

    # Campo booleano obrigatorio para indicar se a musica esta ativa
    ativa = models.BooleanField(
        default=True,
        help_text="Indica se a musica esta ativa no catalogo",
    )

    # Data/hora de criacao do registro salva automaticamente ao criar no banco
    criado_em = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:
        # Ordena do ID mais recente para o mais antigo por padrao
        ordering = ["-id"]
        verbose_name = "Musica"
        verbose_name_plural = "Musicas"

    def __str__(self):
        # Define como cada musica aparece no Django Admin e no shell/logs
        return f"{self.titulo} - {self.album.artista.nome}"


# Modelo de Playlist: uma playlist pode ter varias musicas e uma musica pode estar em varias playlists (N para N)
class Playlist(models.Model):
    # unique=True nao deixa criar duas playlists com o mesmo nome
    nome = models.CharField(
        max_length=100,
        unique=True,
        help_text="Nome da playlist",
    )
    descricao = models.TextField(
        blank=True,
        default="",
        help_text="Descricao da playlist (opcional)",
    )
    publica = models.BooleanField(
        default=True,
        help_text="Indica se a playlist e publica",
    )
    # Data e hora em que a playlist foi criada (preenchida sozinha pelo Django)
    criada_em = models.DateTimeField(
        auto_now_add=True,
    )
    # ManyToManyField cria a ligacao muitos-para-muitos com Musica
    # blank=True permite criar a playlist vazia primeiro e colocar musicas depois
    musicas = models.ManyToManyField(
        Musica,
        related_name="playlists",
        blank=True,
        help_text="Musicas adicionadas na playlist",
    )

    class Meta:
        # Ordena da playlist mais recente para a mais antiga
        ordering = ["-id"]
        verbose_name = "Playlist"
        verbose_name_plural = "Playlists"

    def __str__(self):
        return self.nome
