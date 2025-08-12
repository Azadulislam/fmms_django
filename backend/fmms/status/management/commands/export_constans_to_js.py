import json
import os
from django.core.management.base import BaseCommand
from status.models import Status, StatusType
from status.serializers import StatusSerializer

# You can import from settings or constants.py
STATUS_CHOICES = StatusSerializer(Status.objects.filter(type=StatusType.objects.get(name='active')), many=True).data

class Command(BaseCommand):
    help = "Exports constant data to a JS file"

    def handle(self, *args, **kwargs):
        output_path = os.path.join("static", "constants", "status_choices.js")
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        js_content = f"export const STATUS_CHOICES = {json.dumps(STATUS_CHOICES)};\n"

        with open(output_path, "w", encoding="utf-8") as f:
            f.write(js_content)

        self.stdout.write(self.style.SUCCESS(f"✔ JS file generated at {output_path}"))