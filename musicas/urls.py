from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MusicaViewSet, resumo_catalogo

router = DefaultRouter()
router.register(r'musicas', MusicaViewSet, basename='musica')

urlpatterns = [
    path('musicas/resumo/', resumo_catalogo, name='musicas-resumo'),
    path('', include(router.urls)),
]