from datasets import load_dataset

def load_comi():
    return load_dataset("LingoIITGN/COMI-LINGUA", "NER")

def load_wikiann(lang):
    return load_dataset("wikiann", lang)
