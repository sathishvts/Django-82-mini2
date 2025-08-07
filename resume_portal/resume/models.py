from django.db import models

# Create your models here.
import os
from django.core.exceptions import ValidationError
from django.db import models

def validate_pdf(file):
    if not file.name.endswith('.pdf'):
        raise ValidationError("Only PDF files are allowed.")
    if file.size > 2 * 1024 * 1024:
        raise ValidationError("File size must be under 2MB.")

def resume_upload_path(instance, filename):
    return os.path.join('resumes', filename)

class Resume(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    position = models.CharField(max_length=100)
    resume_file = models.FileField(upload_to=resume_upload_path, validators=[validate_pdf])

    def __str__(self):
        return f"{self.name} - {self.position}"
