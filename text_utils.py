import re


class Cleaning:
      
    def is_phrase_detection(self, text):
        is_phrase = text.strip().startswith('"') and text.endswith('"')
        cleaned = self.parse_query(text)
        return cleaned, is_phrase
     
    def parse_query(self, text):
        cleaned =  re.sub(r"[^a-z0-9\s]", " ", text.lower().replace("'", ""))  #indexer follows query i.e. don't -> dont
        if not cleaned:
            cleaned = []
        else:
            return cleaned
             
class Tokinization:

    def tokinize(self, text):
        tokinized = text.split()
        return tokinized
    
   