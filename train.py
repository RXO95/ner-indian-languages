import torch
from datasets import concatenate_datasets
from transformers import (
    AutoTokenizer,
    AutoModelForTokenClassification,
    TrainingArguments,
    Trainer,
    DataCollatorForTokenClassification
)

from src.load_datasets import load_comi, load_wikiann
from src.tokenize import tokenize_and_align
from src.labels import LABEL_LIST, id2label, label2id


def is_valid(example):
    return example["tokens"] and example["ner_tags"]

# load data
comi = load_comi()
bn = load_wikiann("bn")
kn = load_wikiann("kn")

train_data = concatenate_datasets([
    comi["train"], bn["train"], kn["train"]
])

train_data = train_data.filter(is_valid)

train_data = train_data.map(
    tokenize_and_align,
    batched=True,
    remove_columns=train_data.column_names
)

# model
model = AutoModelForTokenClassification.from_pretrained(
    "xlm-roberta-base",
    num_labels=len(LABEL_LIST),
    id2label=id2label,
    label2id=label2id
)

tokenizer = AutoTokenizer.from_pretrained("xlm-roberta-base")
data_collator = DataCollatorForTokenClassification(tokenizer)

args = TrainingArguments(
    output_dir="/content/drive/MyDrive/indic_social_ner/outputs",
    per_device_train_batch_size=8,
    num_train_epochs=1,
    learning_rate=3e-5,
    logging_steps=50,
    save_strategy="epoch",
    eval_strategy="no",
    report_to="none"
)

trainer = Trainer(
    model=model,
    args=args,
    train_dataset=train_data,
    data_collator=data_collator
)

trainer.train()

trainer.save_model("./outputs/indic_social_ner")
