import os
os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from transformers import pipeline
import torch

torch.set_num_threads(1)
torch.set_num_interop_threads(1)

app = FastAPI(
    title="Indic Multilingual NER API",
    description="Named Entity Recognition for Indian languages and Hinglish social media text",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MODEL_PATH = "./model"
ner_pipeline = None

def get_pipeline():
    global ner_pipeline
    if ner_pipeline is None:
        ner_pipeline = pipeline(
            "ner",
            model=MODEL_PATH,
            tokenizer=MODEL_PATH,
            aggregation_strategy="simple",
            device=-1
        )
    return ner_pipeline

class NERRequest(BaseModel):
    text: str

@app.post("/ner")
def extract_entities(request: NERRequest):
    nlp = get_pipeline()
    results = nlp(request.text)

    return {
        "input_text": request.text,
        "entities": [
            {
                "text": ent["word"],
                "label": ent["entity_group"],
                "confidence": round(float(ent["score"]), 4),
                "source": "model"
            }
            for ent in results
        ]
    }

@app.get("/")
def health():
    return {"status": "NER API running"}
