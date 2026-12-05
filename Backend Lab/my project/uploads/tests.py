import shutil
import tempfile
from io import BytesIO

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .forms import StudentPhotoForm
from .models import StudentDocument

# Uploaded test files go to a temporary folder, not your real media/ folder.
TEMP_MEDIA = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=TEMP_MEDIA)
class UploadViewTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(TEMP_MEDIA, ignore_errors=True)

    def test_valid_document_upload(self):
        uploaded_file = SimpleUploadedFile(
            "notes.pdf",
            b"fake pdf content",
            content_type="application/pdf",
        )

        response = self.client.post(
            reverse("uploads:upload"),
            {
                "student_name": "Aarav Sharma",
                "document": uploaded_file,
            },
        )

        self.assertEqual(response.status_code, 302)

    def test_rejects_large_document(self):
        uploaded_file = SimpleUploadedFile(
            "large.pdf",
            b"x" * (5 * 1024 * 1024 + 1),
            content_type="application/pdf",
        )

        response = self.client.post(
            reverse("uploads:upload"),
            {
                "student_name": "Aarav Sharma",
                "document": uploaded_file,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "smaller than 5 MB")

    def test_rejects_bad_extension(self):
        uploaded_file = SimpleUploadedFile("virus.exe", b"MZ")

        response = self.client.post(
            reverse("uploads:upload"),
            {"student_name": "Aarav Sharma", "document": uploaded_file},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Only PDF, TXT, and DOCX")

    def test_stored_name_is_generated(self):
        uploaded_file = SimpleUploadedFile("my secret name.pdf", b"data")
        self.client.post(
            reverse("uploads:upload"),
            {"student_name": "Aarav Sharma", "document": uploaded_file},
        )

        stored = StudentDocument.objects.get().document.name
        self.assertNotIn("secret", stored)
        self.assertTrue(stored.endswith(".pdf"))


@override_settings(MEDIA_ROOT=TEMP_MEDIA)
class UploadAPITests(TestCase):
    def test_api_valid_upload_returns_201(self):
        uploaded_file = SimpleUploadedFile("notes.pdf", b"data")

        response = self.client.post(
            reverse("uploads:document-api"),
            {"student_name": "Aarav Sharma", "document": uploaded_file},
        )

        self.assertEqual(response.status_code, 201)
        self.assertIn("document", response.json())

    def test_api_rejects_bad_extension(self):
        uploaded_file = SimpleUploadedFile("virus.exe", b"MZ")

        response = self.client.post(
            reverse("uploads:document-api"),
            {"student_name": "Aarav Sharma", "document": uploaded_file},
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("document", response.json())


class PhotoFormTests(TestCase):
    def _image(self, size, name="pic.png"):
        buffer = BytesIO()
        Image.new("RGB", size).save(buffer, format="PNG")
        return SimpleUploadedFile(name, buffer.getvalue(), content_type="image/png")

    def test_valid_image(self):
        form = StudentPhotoForm(files={"photo": self._image((100, 100))})
        self.assertTrue(form.is_valid())

    def test_oversized_dimensions_rejected(self):
        form = StudentPhotoForm(files={"photo": self._image((4001, 10))})
        self.assertFalse(form.is_valid())
        self.assertIn("4000", form.errors["photo"][0])

    def test_fake_image_rejected(self):
        fake = SimpleUploadedFile("fake.jpg", b"not an image")
        form = StudentPhotoForm(files={"photo": fake})
        self.assertFalse(form.is_valid())