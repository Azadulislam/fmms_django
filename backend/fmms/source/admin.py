from django.contrib import admin
from .models import Source

# Register your models here.
@admin.register(Source)
class SourceAdmin(admin.ModelAdmin):
    list_display = ('name', 'amount','month', 'year', 'status', 'created_at', 'updated_at')
    search_fields = ('name',)