from django.contrib import admin
from .models import Status, StatusType

@admin.register(StatusType)
class StatusTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at', 'updated_at')
    search_fields = ('name',)

@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ('title', 'type', 'uid', 'description', 'created_at', 'updated_at')
    list_filter = ('type',)
    search_fields = ('title', 'uid')
