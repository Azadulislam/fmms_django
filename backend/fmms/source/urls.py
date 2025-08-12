from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SourceViewSets
router = DefaultRouter()
router.register(r'source', SourceViewSets)
urlpatterns = []
urlpatterns += router.urls