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