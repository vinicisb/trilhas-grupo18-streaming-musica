from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import MusicasViewSet, ArtistaViewSet, AlbumViewSet, PlaylistViewSet, resumo_catalogo

router = DefaultRouter()
router.register("musicas", MusicasViewSet, basename="musicas")
router.register("artistas", ArtistaViewSet, basename="artistas")
router.register("albuns", AlbumViewSet, basename="albuns")
router.register("playlists", PlaylistViewSet, basename="playlists")

urlpatterns = [
    path("musicas/resumo/", resumo_catalogo, name="musicas-resumo"),
    path("", include(router.urls)),
]