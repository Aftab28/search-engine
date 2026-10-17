import json
import re

index = {}

with open("docu.json", "r", encoding="utf-8") as f:
    documents = json.load(f)
    

for doc_id, document in enumerate(documents, start=1):
    page_title = document["page title"]
    page_text = document["page text"]
    #print(f"Document - {doc_id} contains - {page_title}\n")
    
    page_text = re.sub(r"[^a-z0-9\s]"," ", page_text.lower())
    page_text = page_text.split()
    
    for word in page_text:
       if word not in index:
           index[word] = [doc_id]
       else:
           if doc_id in index[word]:
               continue
           else:
               index[word].append(doc_id)

with open("index.json", "w", encoding="utf-8") as j:
    json.dump(index, j, indent=4, ensure_ascii= False)
    print("index was saved")