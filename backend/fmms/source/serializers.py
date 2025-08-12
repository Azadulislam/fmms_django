from rest_framework import serializers
from .models import *
from status.serializers import StatusSerializer

class SourceSerializer(serializers.ModelSerializer):
    status_detail = StatusSerializer(source='status', read_only=True)
    
    class Meta:
        model = Source
        fields = ['id', 'name', 'uid', 'year', 'month', 'amount', 'status', 'status_detail', 'created_at', 'updated_at']
        read_only_fields = ('uid', 'created_at', 'updated_at')