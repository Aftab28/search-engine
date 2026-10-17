import json
import re

with open("index.json", "r", encoding="utf-8") as f:
    index = json.load(f)

with open("docu.json", "r", encoding="utf-8") as g:
    documents = json.load(g)

query = input("Enter your query: ")
query = re.sub(r"[^a-z0-9\s]", " ", query.lower())
query_words = query.split()

result = set(index.get(query_words[0], []))

for word in query_words[1:]:
    result&= set(index.get(word, []))

print("Intersected Result: ",result)

for doc_id in sorted(result):
    document = documents[doc_id - 1]

    print("Title:", document["page title"])
    print("URL:", document["url"])
    print()