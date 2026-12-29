"""Step 1. Open the assistant to other programs with FastAPI."""

from fastapi import FastAPI
from crashtest.model import ask
from crashtest.data_loader import load_emails
from crashtest.data_loader import load_files
from crashtest.assistant import build_context
from pydantic import BaseModel
app = FastAPI()


class Question(BaseModel):
    question: str

@app.post("/question")
def poser_question(body: Question):
    mails = load_emails("data/emails")
    fichiers = load_files("data/files")
    contexte = build_context(mails, fichiers)
    reponse = ask(body.question, contexte)
    return {"reply": reponse}