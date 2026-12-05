from django.core.validators import FileExtensionValidator
from django.db import models


class StudentDocument(models.Model):
    student_name = models.CharField(max_length=100)
    document = models.FileField(upload_to="student_documents/%Y/%m/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} - {self.document.name}"


class StudentPhoto(models.Model):
    photo = models.ImageField(
        upload_to="student_photos/%Y/%m/",
        validators=[
            FileExtensionValidator(allowed_extensions=["jpg", "jpeg", "png"])
        ],
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)