import json
import re

def phrase_search(query_words, result):
    matching_id = {}
   
    for doc_id in result:
        positions = []

        for word in query_words:
            pos = index[word][str(doc_id)]["positions"]
            positions.append(pos)

        phrase_count = 0 

        for start_pos in positions[0]:
            status = True
            for word_index, word_positions in enumerate(positions):
                if start_pos + word_index in word_positions:
                    status = True
                else:
                    status = False
                    break
            if status:
                phrase_count+= 1
        if phrase_count > 0:
            matching_id[doc_id] = phrase_count
    return matching_id

def And_search(query_words, result):
    for word in query_words[1:]:
            result &= set(int(doc_id) for doc_id in index.get(word, {}))
    return result


with open("index.json", "r", encoding="utf-8") as f:
    index = json.load(f)

with open("docu.json", "r", encoding="utf-8") as g:
    documents = json.load(g)

query = input("Enter your query: ")
query = re.sub(r"[^a-z0-9\s]", " ", query.lower())
query_words = query.split()

result = set(int(doc_id) for doc_id in index.get(query_words[0], {})) 

if query_words and query_words[0].startswith('"') and query_words[-1].endswith('"'):
    query_words[0] = query_words[0].removeprefix('"')
    query_words[-1] = query_words[-1].removesuffix('"')
    result = phrase_search(query_words, result)

# And search result
else:
    result = And_search(query_words,result)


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