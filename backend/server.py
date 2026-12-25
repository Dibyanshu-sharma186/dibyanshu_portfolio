
import os
from pathlib import Path
from io import BytesIO
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException, Form
from fastapi.responses import StreamingResponse
from dotenv import load_dotenv
from pypdf import PdfReader, PdfWriter

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / "backend" / ".env")

BOOK_PASSWORD = os.getenv("BOOK_PASSWORD")
PDF_PATH = BASE_DIR / "private" / "The_Rap_Within_Me.pdf"

app = FastAPI(title="The Rap Within Me - Book API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://dibyanshu-sharma186.github.io"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


def verify_password(password: str):
    if not BOOK_PASSWORD or password != BOOK_PASSWORD:
        raise HTTPException(status_code=401, detail="Incorrect password")


def create_protected_pdf():
    if not PDF_PATH.exists():
        raise HTTPException(status_code=404, detail="Book PDF not found")

    reader = PdfReader(str(PDF_PATH))
    writer = PdfWriter()
    writer.append_pages_from_reader(reader)

    writer.encrypt(
        user_password=BOOK_PASSWORD,
        owner_password=BOOK_PASSWORD,
        algorithm="AES-256"
    )

    output = BytesIO()
    writer.write(output)
    output.seek(0)
    return output


@app.get("/")
def home():
    return {"message": "The Rap Within Me API is running"}


@app.post("/read-book")
def read_book(password: str = Form(...)):
    verify_password(password)
    pdf = create_protected_pdf()

    return StreamingResponse(
        pdf,
        media_type="application/pdf",
        headers={"Content-Disposition": "inline; filename=The_Rap_Within_Me.pdf"}
    )


@app.post("/download-book")
def download_book(password: str = Form(...)):
    verify_password(password)
    pdf = create_protected_pdf()

    return StreamingResponse(
        pdf,
        media_type="application/pdf",
        headers={"Content-Disposition": "attachment; filename=The_Rap_Within_Me.pdf"}
    )
