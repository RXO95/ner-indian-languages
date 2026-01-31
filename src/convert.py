from src.labels import label2id
from src.label_mapper import map_label

def convert_example(example):
    new_tags = []

    for tag in example["ner_tags"]:
        if isinstance(tag, int):
            new_tags.append(tag)
        else:
            mapped = map_label(tag)
            new_tags.append(label2id[mapped])

    example["ner_tags"] = new_tags
    return example
