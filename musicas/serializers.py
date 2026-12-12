from rest_framework import serializers
from .models import Artista, Album, Musica, Playlist


# Serializer de Artista: mostra os dados do cantor/banda e quantos álbuns ele tem
class ArtistaSerializer(serializers.ModelSerializer):
    total_albuns = serializers.SerializerMethodField()

    class Meta:
        model = Artista
        fields = [
            "id",
            "nome",
            "pais",
            "biografia",
            "ativo",
            "total_albuns",
        ]
        read_only_fields = ["id", "total_albuns"]

    def get_total_albuns(self, obj: Artista) -> int:
        return obj.albuns.count()

    def validate_nome(self, value: str) -> str:
        nome_limpo = (value or "").strip()
        if not nome_limpo:
            raise serializers.ValidationError(
                "O nome do artista não pode ser vazio nem conter apenas espaços em branco."
            )
        return nome_limpo

    def validate_pais(self, value: str) -> str:
        pais_limpo = (value or "").strip()
        if not pais_limpo:
            raise serializers.ValidationError(
                "O país de origem do artista não pode ser vazio."
            )
        return pais_limpo


# Serializer de Album: liga o álbum ao artista e calcula o total de músicas
class AlbumSerializer(serializers.ModelSerializer):
    artista_nome = serializers.ReadOnlyField(source="artista.nome")
    total_musicas = serializers.SerializerMethodField()

    class Meta:
        model = Album
        fields = [
            "id",
            "titulo",
            "ano_lancamento",
            "gravadora",
            "capa_url",
            "artista",
            "artista_nome",
            "total_musicas",
        ]
        read_only_fields = ["id", "artista_nome", "total_musicas"]

    def get_total_musicas(self, obj: Album) -> int:
        return obj.musicas.count()

    def validate_titulo(self, value: str) -> str:
        titulo_limpo = (value or "").strip()
        if not titulo_limpo:
            raise serializers.ValidationError(
                "O título do álbum não pode ser vazio nem conter apenas espaços em branco."
            )
        return titulo_limpo

    def validate_ano_lancamento(self, value: int) -> int:
        if value < 1900 or value > 2100:
            raise serializers.ValidationError(
                "O ano de lançamento do álbum deve estar entre 1900 e 2100."
            )
        return value


# Serializer principal das músicas da API (atualizado para o relacionamento com Album e Artista)
class MusicaSerializer(serializers.ModelSerializer):
    album_titulo = serializers.ReadOnlyField(source="album.titulo")
    artista_nome = serializers.ReadOnlyField(source="album.artista.nome")

    class Meta:
        model = Musica
        fields = [
            "id",
            "titulo",
            "album",
            "album_titulo",
            "artista_nome",
            "genero",
            "duracao_seg",
            "reproducoes",
            "lancamento",
            "ativa",
            "criado_em",
        ]
        read_only_fields = [
            "id",
            "album_titulo",
            "artista_nome",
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

    def validate_genero(self, value: str) -> str:
        genero_limpo = (value or "").strip()
        if not genero_limpo:
            raise serializers.ValidationError(
                "O gênero musical não pode ser vazio nem conter apenas espaços em branco."
            )
        return genero_limpo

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


# Serializer de Playlist: exibe as músicas completas na leitura e recebe IDs na escrita
class PlaylistSerializer(serializers.ModelSerializer):
    musicas = MusicaSerializer(many=True, read_only=True)
    musicas_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Musica.objects.all(),
        source="musicas",
        write_only=True,
        required=False,
    )
    total_musicas = serializers.SerializerMethodField()

    class Meta:
        model = Playlist
        fields = [
            "id",
            "nome",
            "descricao",
            "publica",
            "criada_em",
            "musicas",
            "musicas_ids",
            "total_musicas",
        ]
        read_only_fields = ["id", "criada_em", "musicas", "total_musicas"]

    def get_total_musicas(self, obj: Playlist) -> int:
        return obj.musicas.count()

    def validate_nome(self, value: str) -> str:
        nome_limpo = (value or "").strip()
        if not nome_limpo:
            raise serializers.ValidationError(
                "O nome da playlist não pode ser vazio nem conter apenas espaços em branco."
            )
        return nome_limpo
