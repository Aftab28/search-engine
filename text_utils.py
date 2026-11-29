import re

class Tokinize:

    @staticmethod
    def tokinize(text):
        cleaned = re.sub(r"[^a-z0-9\s]", " ", text.lower().replace("'", ""))
        if not cleaned:
            cleaned = []
        else:
            cleaned = cleaned.split()
        return cleaned

import json
import re

class SearchEngine:
    def __init__(self, index_path, documents_path):
        with open(index_path, "r", encoding="utf-8") as f:
            self.index = json.load(f)

        with open(documents_path, "r", encoding="utf-8") as g:
            self.documents = json.load(g)


engine = SearchEngine("docu.json","index.json")

print(len(engine.index))