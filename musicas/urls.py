from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import MusicasViewSet, resumo_catalogo

router = DefaultRouter()
router.register("musicas", MusicasViewSet, basename="musicas")

urlpatterns = [
    path("musicas/resumo/", resumo_catalogo, name="musicas-resumo"),
    path("", include(router.urls)),
]