from django.db import models
from decimal import Decimal
import uuid

# Create your models here.
class StatusType(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']

class Status(models.Model):
    uid = models.CharField(max_length=50, unique=True)
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100)
    type = models.ForeignKey(StatusType, on_delete=models.CASCADE, related_name='statuses')
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.uid:
            self.uid = str(uuid.uuid4())
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['type', 'title']
        unique_together = ['title', 'type']