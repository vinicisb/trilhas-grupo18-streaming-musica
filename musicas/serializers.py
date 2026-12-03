from rest_framework import serializers
from .models import Musica


# Serializer principal das músicas da API
class MusicaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Musica
        fields = [
            "id",
            "titulo",
            "artista",
            "album",
            "genero",
            "duracao_seg",
            "reproducoes",
            "lancamento",
            "ativa",
            "criado_em",
        ]
        read_only_fields = [
            "id",
            "reproducoes",
            "criado_em",
        ]

    def validate_titulo(self, value: str) -> str:
        titulo_limpo = (value or "").strip()
        if not titulo_limpo:
            raise serializers.ValidationError(
                "O título da música não pode ser vazio nem conter apenas espaços em branco."
            )
        return titulo_limpo

    def validate_duracao_seg(self, value: int) -> int:
        try:
            duracao = int(value)
        except (TypeError, ValueError):
            raise serializers.ValidationError(
                "A duração da música deve ficar entre 10 e 3600 segundos."
            )

        if duracao < 10 or duracao > 3600:
            raise serializers.ValidationError(
                "A duração da música deve ficar entre 10 e 3600 segundos."
            )

        return duracao