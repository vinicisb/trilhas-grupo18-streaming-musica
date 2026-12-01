from django.contrib import admin
from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import MusicasViewSet


router = DefaultRouter()
router.register("musicas", MusicasViewSet, basename='musicas')

urlpatterns = router.urls