from pathlib import Path

from rest_framework import serializers

from .models import StudentDocument
from .utils import safe_upload_name


class StudentDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentDocument
        fields = ["id", "student_name", "document", "uploaded_at"]
        read_only_fields = ["id", "uploaded_at"]

    def validate_document(self, uploaded_file):
        if uploaded_file.size > 5 * 1024 * 1024:
            raise serializers.ValidationError("The file must be smaller than 5 MB.")

        allowed_extensions = {"pdf", "txt", "docx"}
        extension = Path(uploaded_file.name).suffix.lower().lstrip(".")
        if extension not in allowed_extensions:
            raise serializers.ValidationError(
                "Only PDF, TXT, and DOCX files are allowed."
            )

        return uploaded_file

    def create(self, validated_data):
        uploaded_file = validated_data.pop("document")
        document = StudentDocument(**validated_data)
        document.document.save(
            safe_upload_name(uploaded_file),
            uploaded_file,
            save=False,
        )
        document.save()
        return document