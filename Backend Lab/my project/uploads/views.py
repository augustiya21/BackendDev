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