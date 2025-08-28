from django.db import models
from .validators import validate_resume_file

def resume_upload_path(instance, filename):
    return f"resumes/{filename}"

class Resume(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    file = models.FileField(upload_to=resume_upload_path, validators=[validate_resume_file], blank=True, null=True)

    def __str__(self):
        return f"{self.name} <{self.email}>"
