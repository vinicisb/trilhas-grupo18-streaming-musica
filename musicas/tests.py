from rest_framework.test import APITestCase
from rest_framework import status
from .models import Artista, Album, Musica

class MusicaAPITests(APITestCase):
    def setUp(self):
        self.artista = Artista.objects.create(nome="Banda X", pais="Brasil")
        self.album = Album.objects.create(
            titulo="Album 1", ano_lancamento=2024, gravadora="Gravadora", artista=self.artista,
        )
        self.musica = Musica.objects.create(
            titulo="Faixa 1", album=self.album, genero="Rock", duracao_seg=180, lancamento="2024-05-01",
        )

    def test_criar_musica_201(self):
        r = self.client.post(
            "/api/musicas/",
            {"titulo": "Faixa 2", "album": self.album.id, "genero": "Rock", "duracao_seg": 200},
            format="json",
        )
        self.assertEqual(r.status_code, status.HTTP_201_CREATED)

    def test_titulo_vazio_400(self):
        r = self.client.post(
            "/api/musicas/",
            {"titulo": "   ", "album": self.album.id, "genero": "Rock", "duracao_seg": 200},
            format="json"
        )
        self.assertEqual(r.status_code, status.HTTP_400_BAD_REQUEST)

    def test_duracao_invalida_400(self):
        r = self.client.post(
            "/api/musicas/",
            {"titulo": "Faixa 2", "album": self.album.id,
             "genero": "Rock", "duracao_seg": 5},
            format="json",
        )
        self.assertEqual(r.status_code, status.HTTP_400_BAD_REQUEST)

    def test_reproduzir_soma_um(self):
        r = self.client.post(f"/api/musicas/{self.musica.id}/reproduzir/")
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertEqual(r.data["reproducoes"], 1)

    def test_reproduzir_404(self):
        r = self.client.post("/api/musicas/9999/reproduzir/")
        self.assertEqual(r.status_code, status.HTTP_404_NOT_FOUND)

    def test_filtro_genero(self):
        r = self.client.get("/api/musicas/?genero__iexact=rock")
        self.assertEqual(r.data["count"], 1)

    def test_filtro_artista(self):
        r = self.client.get("/api/musicas/?artista=banda x")
        self.assertEqual(r.data["count"], 1)

    def test_ano_valido(self):
        r = self.client.get("/api/musicas/?lancamento__year=2024")
        self.assertEqual(r.status_code, status.HTTP_200_OK)
        self.assertEqual(r.data["count"], 1)

    def test_ano_invalido_400(self):
        r = self.client.get("/api/musicas/?lancamento__year=0")
        self.assertEqual(r.status_code, status.HTTP_400_BAD_REQUEST)

    def test_resumo(self):
        r = self.client.get("/api/musicas/resumo/")
        self.assertEqual(r.data["total_musicas"], 1)

    def test_metodo_nao_permitido_405(self):
        r = self.client.delete("/api/musicas/resumo/")
        self.assertEqual(r.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)