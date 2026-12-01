import re

class Tokinization:

    @staticmethod
    def tokinize(text):
        is_phrase = text.strip().startswith('"') and text.endswith('"')
        cleaned = re.sub(r"[^a-z0-9\s]", " ", text.lower().replace("'", ""))  #indexer follows query i.e. don't -> dont
        if not cleaned:
            cleaned = []
        else:
            cleaned = cleaned.split()
        return cleaned, is_phrase