# Indic Multilingual Social Media NER

An end-to-end **multilingual Named Entity Recognition (NER) system for Indian languages and code-mixed social media text**, integrated into a Twitter/X-like web application with an explainable “Community Notes” style interface.

This project focuses on **system-level design** rather than proposing a new model architecture. It demonstrates how a strong multilingual transformer can be adapted, deployed, and presented in a real social-media workflow.

---

## Project Overview

Social media text in Indian languages is highly informal, noisy, and often code-mixed (e.g., Hinglish). Traditional NER systems trained on formal or monolingual corpora perform poorly in such settings.

This project addresses that gap by:
- Fine-tuning a multilingual transformer on multiple Indian-language NER datasets
- Harmonizing heterogeneous datasets and tag schemes
- Deploying the model as a real-time inference API
- Integrating NER output into a social-media-style UI as contextual “Community Notes”

---

## Key Features

- Multilingual NER for Indian languages and code-mixed text
- Supported languages:
  - Hindi
  - Bengali
  - Marathi
  - Kannada
  - Hinglish (Hindi–English code-mixed)
- Entity types:
  - PER (Person)
  - LOC (Location)
  - ORG (Organization)
  - MISC (Miscellaneous)
- Transformer-based model (XLM-RoBERTa)
- Real-time inference via FastAPI
- Firebase-backed social media application
- Contextual NER display only in full post view (not in feed)
- Community Notes–style explainability layer

---

## System Architecture

1. **Model Layer**
   - Base model: XLM-RoBERTa
   - Fine-tuned on harmonized multilingual datasets
   - BIO tagging scheme with consistent label alignment

2. **API Layer**
   - FastAPI-based inference service
   - CPU-safe deployment (threading and tokenizer safety handled)
   - Endpoint:
     ```
     POST /ner
     ```

3. **Application Layer**
   - React + TypeScript frontend
   - Firebase Authentication
   - Firestore for posts and metadata
   - Dedicated post detail page for NER visualization

---

## UI Design Philosophy

- The home feed remains clean and uncluttered
- NER is shown only when a post is opened in full view
- Entity explanations appear above comments, similar to Twitter Community Notes
- Designed to minimize cognitive overload while preserving explainability

---

## Tech Stack

### Backend
- Python 3.10
- PyTorch
- Hugging Face Transformers
- FastAPI
- Uvicorn

### Frontend
- React
- TypeScript
- React Router v6
- Firebase (Auth + Firestore)
- HTML + CSS

### Model
- XLM-RoBERTa (multilingual transformer)

---

## Running the Project

### 1. Backend (NER API)

Create and activate a Python environment, then install dependencies:

```bash
pip install torch transformers fastapi uvicorn
````

Run the API:

```bash
python -m uvicorn api:app --host 127.0.0.1 --port 8001 --workers 1
```

### 2. Frontend (Stellar App)

```bash
npm install
npm run dev
```

Ensure Firebase configuration is set correctly.

---

## Example

Input text:

```
Kal mai Virat Kohli ke match ke liye Mumbai gaya tha
```

NER Output:

* Virat Kohli (PER)
* Mumbai (LOC)

Displayed as contextual notes when the post is opened.

---

## Research Orientation

This project is designed to be **conference and journal publish-friendly**.
It emphasizes:

* Dataset harmonization
* Code-mixed social media NER
* System-level deployment
* Explainable NLP in user-facing applications

No architectural novelty is claimed; instead, the contribution lies in **applied multilingual NER at scale with real-world integration**.

---

## Future Work

* Inline entity highlighting
* Confidence-based filtering
* Human feedback on AI notes
* Extended entity categories
* Cross-lingual zero-shot evaluation
* Comment-level NER and conversational context

---

## License

This project is intended for academic and research use. Licensing details can be added as needed.

---

## Acknowledgements

This work builds on publicly available datasets and prior research in Indian language NER, code-mixed NLP, and multilingual transformers.

## Author
Rakshit Kumar
Shreya Shinde

