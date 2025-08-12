from .serializers import *
from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Source

# Create your views here.
class SourceViewSets(viewsets.ModelViewSet):
    queryset = Source.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]
    serializer_class = SourceSerializer
    lookup_field = 'uid'
    print('okay')
    # def get_serializer_class(self):
    #     if self.action in ['list', 'reivews']:
    #         return 