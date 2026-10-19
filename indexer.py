import json
import re
from collections import Counter

index = {}

with open("docu.json", "r", encoding="utf-8") as f:
    documents = json.load(f)
    

for doc_id, document in enumerate(documents, start=1):
    page_title = document["page title"]
    page_text = document["page text"]
    #print(f"Document - {doc_id} contains - {page_title}\n")
    
    page_text = re.sub(r"[^a-z0-9\s]"," ", page_text.lower())
    page_text = page_text.split()
    page_text = Counter(page_text)

    for word, count in page_text.items():
       if word not in index:
           index[word] = {doc_id:count}
       else:
               index[word][doc_id] = count
    

with open("index.json", "w", encoding="utf-8") as j:
    json.dump(index, j, indent=4, ensure_ascii= False)
    print("index was saved")




with open("index.json", "r", encoding="utf-8") as k:
    fin_re = json.load(k)
    print(fin_re)