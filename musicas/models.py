from django.db import models


class Artista(models.Model):
    nome = models.CharField(
        max_length=120,
        unique=True,
        help_text="Nome do artista ou banda",
    )
    pais = models.CharField(
        max_length=50,
        help_text="Pais de origem do artista",
    )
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
        ordering = ["nome"]
        verbose_name = "Artista"
        verbose_name_plural = "Artistas"

    def __str__(self):
        return self.nome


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
    artista = models.ForeignKey(
        Artista,
        on_delete=models.PROTECT,
        related_name="albuns",
        help_text="Artista principal do album",
    )

    class Meta:
        ordering = ["-ano_lancamento", "titulo"]
        constraints = [
            models.UniqueConstraint(
                fields=["artista", "titulo"],
                name="unique_album_por_artista",
            )
        ]
        verbose_name = "Album"
        verbose_name_plural = "Albuns"

    def __str__(self):
        return f"{self.titulo} - {self.artista.nome}"


class Musica(models.Model):
    # Campos de texto
    titulo = models.CharField(
        max_length=150,
        help_text="Nome da musica",
    )
    artista = models.CharField(
        max_length=120,
        help_text="Nome do artista ou banda",
    )
    album = models.CharField(
        max_length=150,
        blank=True,
        default="",
        help_text="Nome do album (opcional)",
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
        return f"{self.titulo} - {self.artista}"


class Playlist(models.Model):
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
    criada_em = models.DateTimeField(
        auto_now_add=True,
    )
    musicas = models.ManyToManyField(
        Musica,
        related_name="playlists",
        blank=True,
        help_text="Musicas adicionadas na playlist",
    )

    class Meta:
        ordering = ["-id"]
        verbose_name = "Playlist"
        verbose_name_plural = "Playlists"

    def __str__(self):
        return self.nome
