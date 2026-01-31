import os

os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "1"


from transformers import pipeline
import torch

MODEL_PATH = "./model"

device = 0 if torch.cuda.is_available() else -1

print("Device:", "cuda" if device == 0 else "cpu")

ner = pipeline(
    "ner",
    model=MODEL_PATH,
    tokenizer=MODEL_PATH,
    aggregation_strategy="simple",
    device=device
)

def predict(text):
    results = ner(text)

    entities = []
    for ent in results:
        entities.append({
            "text": ent["word"],
            "label": ent["entity_group"],
            "confidence": round(float(ent["score"]), 4),
            "source": "model"
        })

    return entities


if __name__ == "__main__":
    text = "Virat Kholi lives in Mumbai aur unki movie kal release hogi."
    print(predict(text))
