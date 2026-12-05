from django import forms

from .models import StudentDocument, StudentPhoto


class StudentDocumentForm(forms.ModelForm):
    class Meta:
        model = StudentDocument
        fields = ["student_name", "document"]

    def clean_document(self):
        uploaded_file = self.cleaned_data["document"]

        # File size is measured in bytes.
        maximum_size = 5 * 1024 * 1024  # 5 MB
        if uploaded_file.size > maximum_size:
            raise forms.ValidationError("The file must be smaller than 5 MB.")

        allowed_extensions = {"pdf", "txt", "docx"}
        extension = uploaded_file.name.rsplit(".", 1)[-1].lower()
        if extension not in allowed_extensions:
            raise forms.ValidationError(
                "Only PDF, TXT, and DOCX files are allowed."
            )

        return uploaded_file


class StudentPhotoForm(forms.ModelForm):
    class Meta:
        model = StudentPhoto
        fields = ["photo"]

    def clean_photo(self):
        photo = self.cleaned_data["photo"]

        if photo.size > 2 * 1024 * 1024:
            raise forms.ValidationError("The image must be smaller than 2 MB.")

        if photo.image.width > 4000 or photo.image.height > 4000:
            raise forms.ValidationError(
                "The image dimensions must not exceed 4000 by 4000 pixels."
            )

        return photo