from fastapi import FastAPI
from fastapi import UploadFile
from fastapi import File

from fastapi.middleware.cors import CORSMiddleware

import shutil

from rag import process_pdf
from rag import ask_ai

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():

    return {
        "message": "AI Learning Assistant Running"
    }


@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):

    path = f"documents/{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    process_pdf(path)

    return {
        "message": "PDF Uploaded Successfully"
    }


@app.get("/ask")
def ask(question: str):

    result = ask_ai(question)

    return result