from django.contrib import admin

from .models import StudentDocument, StudentPhoto

admin.site.register(StudentDocument)
admin.site.register(StudentPhoto)