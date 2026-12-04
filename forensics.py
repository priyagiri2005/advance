
from PIL import Image
import os
import hashlib


def analyze_image(image_path):
    try:
        image = Image.open(image_path)

        # Verify that the uploaded file is a valid image
        image.verify()

        # Reopen image after verification
        image = Image.open(image_path)

        width, height = image.size
        image_format = image.format
        file_size = os.path.getsize(image_path)

        # Calculate SHA-256 hash
        with open(image_path, "rb") as file:
            image_hash = hashlib.sha256(file.read()).hexdigest()

        # Read image metadata
        exif_data = image.getexif()

        result = {
            "Status": "Analysis Completed",
            "Image Format": image_format,
            "Width": f"{width} pixels",
            "Height": f"{height} pixels",
            "File Size": f"{file_size / 1024:.2f} KB",
            "SHA-256 Hash": image_hash,
            "EXIF Metadata": (
                "Available" if exif_data else "Not Available"
            ),
            "Assessment": (
                "Image processed successfully. "
                "Further forensic analysis is required "
                "to determine authenticity."
            )
        }

        return result

    except Exception as error:
        return {
            "Status": "Analysis Failed",
            "Error": str(error)
        }
