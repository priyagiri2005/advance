
from PIL import Image, ImageChops, ImageEnhance, ExifTags
import numpy as np
import io
import os


def extract_exif(image_path):
    """Extract available EXIF metadata."""

    result = {}

    try:
        image = Image.open(image_path)
        exif_data = image.getexif()

        for tag_id, value in exif_data.items():
            tag = ExifTags.TAGS.get(tag_id, str(tag_id))

            if isinstance(value, bytes):
                value = value.decode("utf-8", errors="replace")

            result[tag] = str(value)

        result["Format"] = str(image.format)
        result["Width"] = image.width
        result["Height"] = image.height
        result["Mode"] = image.mode

    except Exception as error:
        result["Error"] = str(error)

    return result


def get_image_info(image_path):
    """Get basic image information."""

    try:
        image = Image.open(image_path)

        return {
            "filename": os.path.basename(image_path),
            "format": image.format,
            "width": image.width,
            "height": image.height,
            "mode": image.mode,
            "file_size": round(
                os.path.getsize(image_path) / 1024, 2
            )
        }

    except Exception as error:
        return {"error": str(error)}


def perform_ela(image_path):
    """Generate an Error Level Analysis image."""

    try:
        original = Image.open(image_path).convert("RGB")

        buffer = io.BytesIO()
        original.save(buffer, format="JPEG", quality=90)
        buffer.seek(0)

        compressed = Image.open(buffer).convert("RGB")

        difference = ImageChops.difference(
            original, compressed
        )

        extrema = difference.getextrema()
        max_difference = max(
            channel[1] for channel in extrema
        )

        if max_difference == 0:
            scale = 1
        else:
            scale = 255 / max_difference

        ela_image = ImageEnhance.Brightness(
            difference
        ).enhance(scale)

        return ela_image

    except Exception as error:
        raise ValueError(f"ELA failed: {error}")


def analyze_pixel_inconsistency(image_path):
    """Calculate basic neighbouring-pixel variation."""

    try:
        image = Image.open(image_path).convert("RGB")
        pixels = np.asarray(image, dtype=np.float32)

        horizontal = np.abs(
            pixels[:, 1:, :] - pixels[:, :-1, :]
        )

        vertical = np.abs(
            pixels[1:, :, :] - pixels[:-1, :, :]
        )

        return {
            "horizontal_variation": round(
                float(np.mean(horizontal)), 3
            ),
            "vertical_variation": round(
                float(np.mean(vertical)), 3
            ),
            "overall_variation": round(
                float(
                    (np.mean(horizontal) +
                     np.mean(vertical)) / 2
                ), 3
            )
        }

    except Exception as error:
        return {"error": str(error)}


def analyze_noise(image_path):
    """Estimate high-frequency image variation."""

    try:
        image = Image.open(image_path).convert("L")
        pixels = np.asarray(image, dtype=np.float32)

        horizontal = (
            pixels[:, 1:] - pixels[:, :-1]
        )

        vertical = (
            pixels[1:, :] - pixels[:-1, :]
        )

        noise_estimate = (
            np.std(horizontal) + np.std(vertical)
        ) / 2

        return {
            "noise_estimate": round(
                float(noise_estimate), 3
            ),
            "description": (
                "Statistical high-frequency variation; "
                "not proof of image manipulation."
            )
        }

    except Exception as error:
        return {"error": str(error)}
