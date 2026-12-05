from pathlib import Path
from uuid import uuid4


def safe_upload_name(uploaded_file):
    """Return a generated name while preserving the original extension."""
    original_extension = Path(uploaded_file.name).suffix.lower()

    # The UUID makes collisions very unlikely and removes user-controlled names.
    return f"{uuid4().hex}{original_extension}"