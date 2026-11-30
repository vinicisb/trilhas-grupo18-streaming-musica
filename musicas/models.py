from django.db import models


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