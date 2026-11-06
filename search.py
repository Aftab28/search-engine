import json
import re

with open("index.json", "r", encoding="utf-8") as f:
    index = json.load(f)

with open("docu.json", "r", encoding="utf-8") as g:
    documents = json.load(g)

def phrase_search(query_words, result):
    matching_id = []
    for doc_id in result:
        first_position = index[query_words[0]][str(doc_id)]["positions"]
        second_position = index[query_words[1]][str(doc_id)]["positions"]
        for i in first_position:
          if first_position[i] + 1 in second_position:
              matching_id.append(doc_id)
          else:
              continue
    return matching_id

query = input("Enter your query: ")
query = re.sub(r"[^a-z0-9\s]", " ", query.lower())
query_words = query.split()

# And search result
result = set(int(doc_id) for doc_id in index.get(query_words[0], {}))
for word in query_words[1:]:
    result &= set(int(doc_id) for doc_id in index.get(word, {}))


# Scoring algorithm
scores = {}
for doc_id in result:
    score = 0
    for word in query_words:
        score += index[word].get(str(doc_id), {}).get("count", 0)
    scores[doc_id] = score

# Documents retrieval 
for doc_id, score in sorted(
    scores.items(),
    key=lambda item: item[1],
    reverse=True
):
    document = documents[doc_id - 1]

    print("Score", score)
    print("Title:", document["page title"])
    print("URL:", document["url"])
    print()