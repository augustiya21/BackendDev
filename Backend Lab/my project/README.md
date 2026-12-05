# Django File Uploads: Forms and REST API

A small Django project that accepts file uploads safely. Users can upload a document through a normal HTML form or through a REST API. Every file is checked on the server, renamed to a random name, and saved in a `media/` folder.

This README has two parts:

- **Part 1** explains what the project is.
- **Part 2** is a complete, step-by-step guide to build it yourself from an empty folder. Every file is included, so you can follow it without anything else.

---

# Part 1: About the project

## What it does

- Upload a document (PDF, TXT or DOCX, up to 5 MB) with a student name through a web form
- Upload the same kind of document through a REST API built with Django REST Framework
- Reject files that are too big or have a disallowed extension
- Save each file under a random UUID name instead of the user's own filename
- Store only the file's path in the database, and the file itself in `media/`
- Include an image model (`StudentPhoto`) that checks the file really is an image, with size and dimension limits
- Automated tests for the main cases

## How a file travels

```
Browser (or API client)
   |  multipart/form-data
   v
Django view / API view
   |  request.FILES
   v
Validation  ->  safe random filename
   v
Saved in media/    (the database stores only the path)
```

## Tech stack

- Python 3.12 or newer
- Django
- Django REST Framework
- Pillow (needed for `ImageField`)
- uv (package and project manager)
- SQLite (Django's default database)

## Final project structure

```
django-uploads-demo/
├── manage.py
├── pyproject.toml
├── db.sqlite3
├── media/                      # uploaded files are saved here
├── students_project/           # project settings and main URLs
│   ├── settings.py
│   └── urls.py
└── uploads/                    # the app with all the upload code
    ├── models.py               # StudentDocument, StudentPhoto
    ├── forms.py                # form validation (size, extension, image rules)
    ├── utils.py                # safe_upload_name(): random UUID filenames
    ├── views.py                # upload page and success page
    ├── urls.py                 # routes for the pages and the API
    ├── serializers.py          # API validation and saving
    ├── api_views.py            # API endpoint
    ├── admin.py                # registers the models in the admin
    ├── tests.py                # automated tests
    └── templates/uploads/
        ├── upload_document.html
        └── upload_success.html
```

## Key ideas

| Idea | Why it matters |
| --- | --- |
| Validate on the server | The HTML `accept` attribute can be bypassed with a custom request. |
| Rename every file | A user's filename can contain path tricks or clash with another file. |
| Check content, not just the extension | A text file renamed to `.jpg` keeps its extension but is not an image. |
| Validate at every entry point | The API must not depend on the HTML form, so each has its own checks. |
| Keep `static/` and `media/` apart | Your own CSS/JS and user uploads have different security and deployment rules. |

---

# Part 2: Build it yourself, step by step

The commands are written for **Windows PowerShell**. On macOS or Linux, the same commands work in a terminal, with the small differences noted.

## Before you start

You need:

1. **Python 3.12 or newer.** Check with `python --version`.
2. **uv.** Check with `uv --version`. If it says the command isn't found, install it:

   Windows (PowerShell):

   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

   macOS / Linux:

   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

   Then **close the terminal and open a new one**, so it can find `uv`.
3. A code editor such as VS Code.

> Tip: use a short folder path with no spaces, such as `D:\django-uploads-demo`. Paths with spaces or unusual characters can cause odd errors with some tools.

## Step 1: Create the project

```powershell
mkdir django-uploads-demo
cd django-uploads-demo
uv init --bare
uv add django pillow djangorestframework
uv run django-admin startproject students_project .
uv run python manage.py startapp uploads
```

Notes:

- `uv init --bare` creates only a `pyproject.toml`. Do not use plain `uv init`, which adds files and settings Django does not need.
- Don't name the folder `students_project`. That name is used for the Django project, and a folder with the same name causes a "conflicts with the name of an existing Python module" error.
- Type `uploads` carefully (with the "s") in `startapp`. A typo creates a different app folder.

Check the result with `dir` (or `ls`). You should see `manage.py`, `pyproject.toml`, `students_project` and `uploads`.

Optional check that Django runs:

```powershell
uv run python manage.py runserver
```

Open `http://127.0.0.1:8000/`. You should see Django's rocket page. Press `Ctrl+C` to stop the server.

## Step 2: Register the apps and configure media

Open `students_project/settings.py`.

**1.** Find `INSTALLED_APPS` and add `'rest_framework'` and `'uploads'` at the end. Each line must appear only once:

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'uploads',
]
```

**2.** At the very bottom of the file, add:

```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

`MEDIA_ROOT` is the folder on disk where uploaded files are saved. `MEDIA_URL` is the web address prefix used to reach them.

## Step 3: Create the files

`startapp` does not create every file the app needs. Create the missing ones.

Windows PowerShell:

```powershell
New-Item uploads\forms.py, uploads\utils.py, uploads\urls.py, uploads\serializers.py, uploads\api_views.py -ItemType File
mkdir uploads\templates\uploads
New-Item uploads\templates\uploads\upload_document.html, uploads\templates\uploads\upload_success.html -ItemType File
```

macOS / Linux:

```bash
touch uploads/forms.py uploads/utils.py uploads/urls.py uploads/serializers.py uploads/api_views.py
mkdir -p uploads/templates/uploads
touch uploads/templates/uploads/upload_document.html uploads/templates/uploads/upload_success.html
```

## Step 4: The models

Replace everything in `uploads/models.py` with:

```python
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
```

What it does:

- `FileField` stores only the file's path in the database, never the file itself.
- `upload_to` sorts files into year and month folders so one folder does not fill up.
- `ImageField` asks Pillow to open the file, so a fake image is rejected.
- `FileExtensionValidator` limits photos to JPG, JPEG and PNG.

Now create the database tables:

```powershell
uv run python manage.py makemigrations uploads
uv run python manage.py migrate
```

You should see `Create model StudentDocument` and `Create model StudentPhoto`.

## Step 5: The forms (validation)

Put this in `uploads/forms.py`:

```python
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
```

How it works: Django automatically calls any method named `clean_<fieldname>` while checking a form. An error raised there appears next to that field.

## Step 6: The safe filename function

Put this in `uploads/utils.py`:

```python
from pathlib import Path
from uuid import uuid4


def safe_upload_name(uploaded_file):
    """Return a generated name while preserving the original extension."""
    original_extension = Path(uploaded_file.name).suffix.lower()

    # The UUID makes collisions very unlikely and removes user-controlled names.
    return f"{uuid4().hex}{original_extension}"
```

This throws away the user's filename and generates a random one (like `691fa5ec....pdf`), keeping only the extension. It only chooses a safe storage name. It does not check what is inside the file.

## Step 7: The views

Replace everything in `uploads/views.py` with:

```python
import logging

from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import StudentDocumentForm
from .utils import safe_upload_name


logger = logging.getLogger(__name__)


def upload_document(request):
    if request.method == "POST":
        # request.FILES contains uploaded files. request.POST alone is not enough.
        form = StudentDocumentForm(request.POST, request.FILES)

        if form.is_valid():
            document = form.save(commit=False)

            # Save using a generated name instead of the user's original name.
            uploaded_file = form.cleaned_data["document"]
            document.document.save(
                safe_upload_name(uploaded_file),
                uploaded_file,
                save=False,
            )
            document.save()

            logger.info(
                "Document uploaded: id=%s student=%s",
                document.id,
                document.student_name,
            )
            messages.success(request, "Document uploaded successfully.")
            return redirect("uploads:upload-success")
    else:
        form = StudentDocumentForm()

    return render(
        request,
        "uploads/upload_document.html",
        {"form": form},
    )


def upload_success(request):
    return render(request, "uploads/upload_success.html")
```

How it works:

- One view handles two cases. A GET shows an empty form. A POST validates and saves.
- `request.POST` holds the text fields and `request.FILES` holds the file. The form needs both.
- `commit=False` builds the object without saving it, so the file can be stored under the generated name first.
- After a successful save the view redirects, so refreshing the success page does not upload the file again.

## Step 8: The URLs

Put this in `uploads/urls.py`:

```python
from django.urls import path

from . import api_views, views


app_name = "uploads"

urlpatterns = [
    path("document/", views.upload_document, name="upload"),
    path("document/success/", views.upload_success, name="upload-success"),
    path(
        "api/documents/",
        api_views.StudentDocumentUploadAPIView.as_view(),
        name="document-api",
    ),
]
```

`app_name = "uploads"` is the namespace. It is why the view says `redirect("uploads:upload-success")`: "in the app `uploads`, the URL named `upload-success`".

Replace everything in `students_project/urls.py` with:

```python
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    path("admin/", admin.site.urls),
    path("uploads/", include("uploads.urls")),
]


# Development convenience only. Do not use this as the production file server.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

The `if settings.DEBUG` block lets Django serve uploaded files while you develop. It must not be used as the production file server.

## Step 9: The templates

`uploads/templates/uploads/upload_document.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Upload Student Document</title>
</head>
<body>
    <h1>Upload Student Document</h1>

    <form method="post" enctype="multipart/form-data">
        {% csrf_token %}
        {{ form.non_field_errors }}
        {{ form.as_p }}
        <button type="submit">Upload</button>
    </form>
</body>
</html>
```

`uploads/templates/uploads/upload_success.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Upload Complete</title>
</head>
<body>
    <h1>Upload complete</h1>
    <a href="{% url 'uploads:upload' %}">Upload another document</a>
</body>
</html>
```

`enctype="multipart/form-data"` is essential. Without it the browser sends the text fields but leaves the file out. `{% csrf_token %}` protects the form against forged submissions.

## Step 10: Check and try the web form

```powershell
uv run python manage.py check
uv run python manage.py runserver
```

`check` should print `System check identified no issues`.

Open **http://127.0.0.1:8000/uploads/document/** and:

1. Enter a student name and choose a small PDF.
2. Click **Upload**. You should land on the "Upload complete" page.
3. Look in your project folder. A `media/student_documents/<year>/<month>/` folder now holds your file under a random name.
4. Go back and try a `.exe` file, or a file over 5 MB. You should stay on the form and see an error.

> The root address `http://127.0.0.1:8000/` shows a 404 page. That is expected, because no page is defined there. Use `/uploads/document/`.

## Step 11: The REST API

Put this in `uploads/serializers.py`:

```python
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
```

Put this in `uploads/api_views.py`:

```python
import logging

from rest_framework import status
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import StudentDocumentSerializer


logger = logging.getLogger(__name__)


class StudentDocumentUploadAPIView(APIView):
    # These parsers allow a multipart/form-data request with a file.
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        serializer = StudentDocumentSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        document = serializer.save()
        logger.info("API document uploaded: id=%s", document.id)

        return Response(
            StudentDocumentSerializer(document).data,
            status=status.HTTP_201_CREATED,
        )
```

The serializer is the API version of the form. It repeats the same rules, because the API must not depend on the HTML form. `MultiPartParser` is what lets the API accept a file.

The API route was already added in Step 8.

### Test the API with curl

Keep the server running in one terminal. Put a small `sample.pdf` in the project folder (the one with `manage.py`). Open a **second** terminal in the same folder and run:

Windows PowerShell (use `curl.exe`, because plain `curl` is an alias for something else):

```powershell
curl.exe -X POST http://127.0.0.1:8000/uploads/api/documents/ -F "student_name=Aarav Sharma" -F "document=@./sample.pdf"
```

macOS / Linux:

```bash
curl -X POST http://127.0.0.1:8000/uploads/api/documents/ -F "student_name=Aarav Sharma" -F "document=@./sample.pdf"
```

A valid upload returns `201 Created` with JSON like this:

```json
{
  "id": 1,
  "student_name": "Aarav Sharma",
  "document": "/media/student_documents/2026/12/50321c2567d141fd8db6c8fd740a13b8.pdf",
  "uploaded_at": "2026-12-05T05:54:57.281077Z"
}
```

Now try a bad file:

```powershell
echo hi > bad.exe
curl.exe -X POST http://127.0.0.1:8000/uploads/api/documents/ -F "student_name=Aarav" -F "document=@./bad.exe"
```

It returns `400 Bad Request`:

```json
{
  "document": ["Only PDF, TXT, and DOCX files are allowed."]
}
```

## Step 12: The admin (and trying the photo upload)

Put this in `uploads/admin.py`:

```python
from django.contrib import admin

from .models import StudentDocument, StudentPhoto

admin.site.register(StudentDocument)
admin.site.register(StudentPhoto)
```

Create a login:

```powershell
uv run python manage.py createsuperuser
```

It asks for a username, an email (you can leave it blank) and a password. Nothing appears on screen while you type a password, which is normal. For a local demo you can answer `y` if Django warns that the password is weak.

Start the server, open **http://127.0.0.1:8000/admin/**, log in, and click **Student photos → Add**.

- A normal JPG or PNG saves.
- A text file renamed to `fake.jpg` is rejected with an "upload a valid image" error. This shows why checking the extension alone is not enough.
- A `.pdf` uploaded as a photo is rejected by the extension validator.

The admin uses only the model's own validators, so the 2 MB and 4000 x 4000 pixel limits from `StudentPhotoForm` are not applied there. Those limits are covered by the tests.

## Step 13: The tests

Replace everything in `uploads/tests.py` with:

```python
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
```

Run them:

```powershell
uv run python manage.py test uploads
```

You should see `Ran 9 tests` and `OK`.

The tests cover a valid upload, an oversized file, a disallowed extension, generated filenames, the API's `201` and `400` responses, and the photo rules. Test uploads are saved in a temporary folder, so they do not fill your real `media/` folder. The fake PDF content is enough to test size and flow, but it is not a real PDF. For production-grade content validation, use real files and a parser or scanner suited to the file type.

---

# Reference

## Validation rules

| Upload | Rules |
| --- | --- |
| Document | Maximum 5 MB. Extension must be PDF, TXT or DOCX. |
| Photo | Maximum 2 MB. Extension must be JPG, JPEG or PNG. Must be a real image. Maximum 4000 x 4000 pixels. |

## Useful addresses

| What | Address |
| --- | --- |
| Upload page | http://127.0.0.1:8000/uploads/document/ |
| Upload API (POST only) | http://127.0.0.1:8000/uploads/api/documents/ |
| Admin | http://127.0.0.1:8000/admin/ |

Opening the API address in a browser shows "Method not allowed". That is correct, because it only accepts POST.

## Running an already-built copy

If you already have the finished project folder (with `manage.py`), you do not need Part 2:

```powershell
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

## static/ versus media/

- `static/` holds your own files such as CSS and JavaScript.
- `media/` holds files that users upload.

Keep them separate. They have different security, ownership and deployment rules, and users must never be able to upload into the static folder.

## Notes for production

This project is set up for development. Before putting something like it online:

- Django's `static()` helper serves uploaded files only when `DEBUG = True`. In production, let Nginx, Caddy, a CDN or object storage (such as S3) serve them, so the application server stays free for application logic.
- Set `DEBUG = False`, configure `ALLOWED_HOSTS`, and use HTTPS.
- Set upload size limits at the reverse proxy as well as in the application.
- Check file contents, not only the extension. Consider virus scanning for documents.
- Keep private files private, and require login and permission checks for downloads.
- Do not keep uploads in a container's temporary filesystem. Use a persistent volume or object storage.
- Keep storage credentials out of the code and out of Git.

## Troubleshooting

| Problem | Cause and fix |
| --- | --- |
| `uv` is not recognized | uv is not installed, or the terminal was not reopened after installing. Install it and open a new terminal. |
| `conflicts with the name of an existing Python module` | A folder or file named `students_project` already exists, or the uv project is named the same. Use a different folder name and start again. |
| `Expected a Python module at: src\...\__init__.py` | The project was created with plain `uv init`. Use `uv init --bare`. |
| `Application labels aren't unique, duplicates: staticfiles` | `django.contrib.staticfiles` appears twice in `INSTALLED_APPS`. Remove the duplicate. |
| `Model class ... isn't in an application in INSTALLED_APPS` | `'uploads'` is missing from `INSTALLED_APPS`. |
| 404 at `http://127.0.0.1:8000/` | Expected. Use `/uploads/document/`. |
| The file is missing from `request.FILES` | Check that the form has `enctype="multipart/form-data"` and that the view uses `StudentDocumentForm(request.POST, request.FILES)`. |
| Uploaded file URL returns 404 | Check `MEDIA_URL`, `MEDIA_ROOT` and the `static()` lines in `students_project/urls.py`. |
| `curl: (26) Failed to open/read local data` | curl cannot find the file. Make sure `sample.pdf` is in the folder you run the command from. |
| `createsuperuser` says blank passwords aren't allowed | Nothing shows while typing a password. Type it and press Enter, then type it again. |
| A folder cannot be renamed or deleted because it is in use | Stop the server with `Ctrl+C` and close editor tabs and Explorer windows that use that folder. |

## Based on

The tutorial "Django File Uploads: Normal Forms and REST APIs".
