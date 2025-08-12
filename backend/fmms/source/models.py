from pickle import TRUE
from django.db import models
from decimal import Decimal
from status.models import Status
import uuid
import random
import string

class Source(models.Model):
    name = models.CharField(max_length=100)
    uid = models.CharField(max_length=100, blank=TRUE)
    year = models.IntegerField()
    month = models.IntegerField()
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    status = models.ForeignKey(
        Status,
        on_delete=models.CASCADE,
        limit_choices_to={'type__name': 'active'}
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def generate_uid(self):
        """Generate a unique UID for the source"""
        # Create a prefix based on name (first 3 characters, uppercase)
        prefix = self.name[:3].upper() if self.name else 'SRC'
        
        # Add year and month
        year_month = f"{self.year}{self.month:02d}"
        
        # Add a random string for uniqueness
        random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        
        # Combine all parts
        uid = f"{prefix}-{year_month}-{random_str}"
        
        return uid

    def save(self, *args, **kwargs):
        # Generate UID if it doesn't exist
        if not self.uid:
            self.uid = self.generate_uid()
            # Ensure uniqueness
            while Source.objects.filter(uid=self.uid).exists():
                self.uid = self.generate_uid()
        super(Source, self).save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} - {self.amount}"
    class Meta:
        ordering = ['-created_at']
