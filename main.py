
from pathlib import Path

from fastapi import FastAPI, Request, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

# Project directories
BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent

STATIC_DIR = PROJECT_DIR / "static"
TEMPLATE_DIR = PROJECT_DIR / "templates"

UPLOAD_DIR = PROJECT_DIR / "uploads"
REPORT_DIR = PROJECT_DIR / "reports"

# Create folders
for folder in [STATIC_DIR, TEMPLATE_DIR, UPLOAD_DIR, REPORT_DIR]:
    folder.mkdir(parents=True, exist_ok=True)

# FastAPI application
app = FastAPI(
    title="Advanced Digital Media Forensics",
    description="Digital Media Forensic Analysis System",
    version="1.0.0"
)

# Static files
app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIR)),
    name="static"
)

# Templates
templates = Jinja2Templates(directory=str(TEMPLATE_DIR))


# Homepage
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "result": None,
            "filename": None
        }
    )


# Image analysis
@app.post("/analyze", response_class=HTMLResponse)
async def analyze_media(
    request: Request,
    file: UploadFile = File(...)
):

    allowed_extensions = {".jpg", ".jpeg", ".png"}

    filename = Path(file.filename or "").name
    extension = Path(filename).suffix.lower()

    if extension not in allowed_extensions:
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "result": "Unsupported file format. Please upload JPG, JPEG or PNG.",
                "filename": filename
            }
        )

    # Read uploaded file
    content = await file.read()

    if not content:
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "result": "The uploaded file is empty.",
                "filename": filename
            }
        )

    # Save uploaded image
    file_path = UPLOAD_DIR / filename
    file_path.write_bytes(content)

    # Import forensic analysis function
    from app.forensics import analyze_image

    try:
        result = analyze_image(str(file_path))

    except Exception as error:
        result = {
            "Analysis Status": "Failed",
            "Error": str(error)
        }

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "result": result,
            "filename": filename
        }
    )


# Health check
@app.get("/health")
async def health_check():
    return {
        "status": "success",
        "message": "Advanced Digital Media Forensics is running"
    }


# Application information
@app.get("/api/info")
async def application_info():
    return {
        "application": "Advanced Digital Media Forensics",
        "version": "1.0.0",
        "modules": [
            "Image Analysis",
            "EXIF Metadata",
            "Error Level Analysis",
            "Pixel Analysis",
            "Noise Analysis",
            "File Metadata"
        ]
    }
