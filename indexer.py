import json
import re
from collections import Counter

index = {}

with open("docu.json", "r", encoding="utf-8") as f:
    documents = json.load(f)
    

for doc_id, document in enumerate(documents, start=1):
    page_title = document["page title"]
    page_text = document["page text"]

    for doc_id in [1, 2]:
       print(doc_id, documents[doc_id - 1]["url"])

#     page_text = re.sub(r"[^a-z0-9\s]"," ", page_text.lower())
#     page_text = page_text.split()
    


#     for pos, word_position in enumerate(page_text):
#         if word_position not in index:
#             index[word_position] = {
#                 doc_id: {
#                     "positions": [pos],
#                     "count": 1
#                 }
#             }
#         elif doc_id not in index[word_position]:
#             index[word_position][doc_id] = {
#                 "positions": [pos],
#                 "count": 1
#             }

#         else:
#             index[word_position][doc_id]["positions"].append(pos)
#             index[word_position][doc_id]["count"]+=1


# with open("index.json", "w", encoding="utf-8") as j:
#     json.dump(index, j, indent=4, ensure_ascii= False)
#     print("index was saved")




# with open("index.json", "r", encoding="utf-8") as k:
#     fin_re = json.load(k)
#     print(fin_re)