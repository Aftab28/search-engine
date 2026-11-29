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
