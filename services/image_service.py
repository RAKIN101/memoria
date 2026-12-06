import secrets
from pathlib import Path
from PIL import Image, ImageOps

ALLOWED = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp"}

def process_upload(file_storage, original_dir: Path, thumbnail_dir: Path):
    file_storage.stream.seek(0)
    header = file_storage.stream.read(16)
    file_storage.stream.seek(0)
    from PIL import Image as PILImage
    try:
        with PILImage.open(file_storage.stream) as test:
            test.verify()
    except Exception:
        raise ValueError("The uploaded file is not a valid image")
    file_storage.stream.seek(0)
    mime = file_storage.mimetype
    if mime not in ALLOWED:
        raise ValueError("Only JPEG, PNG, and WebP images are allowed")

    suffix = ALLOWED[mime]
    name = secrets.token_hex(16) + suffix
    original_dir.mkdir(parents=True, exist_ok=True)
    thumbnail_dir.mkdir(parents=True, exist_ok=True)
    original = original_dir / name
    thumb = thumbnail_dir / ("thumb-" + name)

    try:
        with Image.open(file_storage.stream) as image:
            image = ImageOps.exif_transpose(image).convert("RGB")
            image.save(original, format="JPEG" if suffix == ".jpg" else ("PNG" if suffix == ".png" else "WEBP"), quality=92)
            thumbnail = ImageOps.contain(image, (900, 900), method=Image.Resampling.LANCZOS)
            thumbnail.save(thumb, format="JPEG", quality=84, optimize=True)
    except Exception:
        for path in (original, thumb):
            if path.exists(): path.unlink()
        raise ValueError("Image processing failed")
    return str(original.relative_to(original_dir.parent.parent)), str(thumb.relative_to(original_dir.parent.parent))
