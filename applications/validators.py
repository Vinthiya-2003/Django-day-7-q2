import os
from django.core.exceptions import ValidationError

def validate_resume_file(value):
    ext = os.path.splitext(value.name)[1].lower()
    valid_extensions = ['.pdf', '.doc', '.docx']
    if ext not in valid_extensions:
        raise ValidationError('Unsupported file format. Use PDF, DOC or DOCX only.')
    # optional: size limit (2 MB)
    max_size = 2 * 1024 * 1024
    if value.size > max_size:
        raise ValidationError('File too large. Max 2 MB allowed.')
