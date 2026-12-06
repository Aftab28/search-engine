# import re
# import json


# class SearchEngine:

#     def __init__(self, index_path, documents_path):
#         with open(index_path, "r", encoding="utf-8") as f:
#             self.index = json.load(f)

#         with open(documents_path, "r", encoding="utf-8") as g:
#             self.documents = json.load(g)

#     def _and_docs(self, words):

#         result = set()
#         if not words:
#             return result
        
   
#         result = set(int(doc_id) for doc_id in self.index.get(words[0], {}))
#         for word in words[1:]:
#             result &= set(int(doc_id) for doc_id in self.index.get(word, {}))
#         return result

#     def _or_docs(self, words):
#             result = set()
#             if not words:
#                 return result
            
           
#             for word in words:
#                 result |= set(int(doc_id) for doc_id in self.index.get(word, {}))
#             return result

# engine = SearchEngine("index.json","docu.json")

# query = input("enter: ")
# clean_text = re.sub(r"[^a-z0-9\s]", " ", query.lower())
# query_words = clean_text.split()

# id = engine._and_docs(query_words)

# print(id)

# pos = self.index[word][str(doc_id)]["positions"]

# pos = self.index.get(word, {}).get(str(doc_id), {})["positions"]

import json, pathlib, urllib.request
docs = json.load(open("docu.json", encoding="utf-8"))
out = pathlib.Path("raw_html"); out.mkdir(exist_ok=True)
for i in range(0, len(docs), 10):
    req = urllib.request.Request(docs[i]["url"], headers={"User-Agent": "Mozilla/5.0"})
    (out / f"page_{i+1:03d}.html").write_bytes(urllib.request.urlopen(req, timeout=20).read())