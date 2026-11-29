import json
import re

class SearchEngine:
    def __init__(self, index_path, documents_path):
        with open(index_path, "r", encoding="utf-8") as f:
            self.index = json.load(f)

        with open(documents_path, "r", encoding="utf-8") as g:
            self.documents = json.load(g)

    def _and_docs(self, words):
        result = set()
        if not words:
            return result
        
     # empty set is returned for no word existence
        result = set(int(doc_id) for doc_id in self.index.get(words[0], {}))
        for word in words[1:]:
            result &= set(int(doc_id) for doc_iid in self.index.get(word, {}))
        return result

    def _or_docs(self, words):
        result = set()
        if not words:
            return result
        
         # empty set is returned for no word existence
        for word in words:
            result |= set(int(doc_id) for doc_id in self.index.get(word, {}))
        return result

def And_search(query_words, result):
    for word in query_words[1:]:
            result &= set(int(doc_id) for doc_id in index.get(word, {}))
    return result

def And_search_scoring(result, query_words):
    scores = {}
    for doc_id in result:
        score = 0
        for word in query_words:
            score += index[word].get(str(doc_id), {}).get("count", 0)
        scores[doc_id] = score
    return scores

def Or_search(query_words, result):
    for word in query_words[1:]:
        result |= set(int(doc_id) for doc_id in index.get(word, {}))
    return result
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
    print(matching_id)
    return matching_id

def safe_query_mode(query):
    clean_text = re.sub(r"[^a-z0-9\s]", " ", query.lower())
    if not clean_text:
        print("Invalid query (empty, only spaces, or only punctuation)")
    query_words = clean_text.split()

    enable_OR = False
    for words in query_words:
        if words not in index:
            enable_OR = True
        else:
            continue

    return query_words, enable_OR



query = input("Enter your query: ")
is_phrase = query.startswith('"') and query.endswith('"')
query_words, enable_OR = safe_query_mode(query)

# query = re.sub(r"[^a-z0-9\s]", " ", query.lower())
# query_words = query.split()

result = set(int(doc_id) for doc_id in index.get(query_words[0], {})) 

# if is_phrase:
#     do phrase_result
#         if (phrase_result == 0)
#             Or_search
# else:
#     do And_search
#     if (phrase_result == 0)
#                 Or_search

if is_phrase:
    if enable_OR:
        phrase_result = Or_search(query_words, result)
        final_score = phrase_result.copy()
    else:
        phrase_result = phrase_search(query_words, result)
        #result = set(phrase_result.keys())
        final_score = phrase_result.copy()

else:
    if enable_OR:
        result = Or_search(query_words, result)
        final_score = And_search_scoring(result, query_words)
    else:
        result = And_search(query_words,result)
        final_score = And_search_scoring(result, query_words)

        # for doc_id in result:
        #     for check in final_score[doc_id]:
        #         if all()


# Documents retrieval 
for doc_id, score in sorted(
    final_score.items(),
    key=lambda item: item[1],
    reverse=True
):
    document = documents[doc_id - 1]

    print("Score", score)
    print("Title:", document["page title"])
    print("URL:", document["url"])
    print()