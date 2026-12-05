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