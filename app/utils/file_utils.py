import base64
import io
import os
import tempfile
from PIL import Image

def decode_image(base64_string):
    """تحويل Base64 إلى كائن Image."""
    image_data = base64.b64decode(base64_string)
    return Image.open(io.BytesIO(image_data))

def save_temp_image(image, suffix=".jpg"):
    """حفظ الصورة في ملف مؤقت وإرجاع المسار."""
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        path = tmp.name
        image.save(path, format='JPEG')
    return path

def save_temp_annotation(annotation_line):
    """حفظ ملف التصنيف (.txt) وإرجاع المسار."""
    with tempfile.NamedTemporaryFile(suffix='.txt', delete=False) as tmp:
        path = tmp.name
        tmp.write(annotation_line.encode())
    return path

def delete_temp_file(path):
    """حذف ملف مؤقت."""
    if os.path.exists(path):
        os.unlink(path)