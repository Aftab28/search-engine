import json
import re
from text_utils import Tokinize
from dataclasses import dataclass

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

    def _score(self, result, words):
        scores = {}
        for doc_id in result:
            for word in words:
                score += self.index.get(word, {}).get(str(doc_id), {}).get("count", 0)
            scores[doc_id] = score
        return scores

    def _sorting(self, scores):
        sorted_result = sorted(scores.items(), key=lambda x: (-x[1], x[0]))
        return sorted_result
    

    def _phrase_docs(self, words):
        if not words:
            return {}
        
        matching_id = {}
        same_document = self._and_docs(words)
        for doc_id in same_document:
            positions = []
        
            for word in words:
                pos = self.index.get(word, {}).get(str(doc_id), {}).get("positions", [])
                positions.append(pos)
        
            phrase_count = 0 
            for start_pos in positions[0]:
                boolean_result = all(start_pos + word_index in word_positions for word_index, word_positions in enumerate(positions))
                if boolean_result:
                    phrase_count+= 1
            if phrase_count > 0:
                matching_id[doc_id] = phrase_count         
        return matching_id
    
    def _build_results(self, sorted_scores):
        results = []

        for doc_id, final_scores in sorted_scores:
            document = self._get_document(doc_id)

            if document is None:
                continue

            result = SearchResult(
                doc_id = doc_id,
                score = final_scores,
                title = document["page title"],
                url = document["url"]
            )

            results.append(result)
        return results

    def search(self, query):
        query, is_phrase = Tokinize.tokinize(query)
        if not query:
            return []
        
        if is_phrase:
            result = self._phrase_docs(query)
            if result:
                sorted_scores = self._sorting(result)
                return self._build_results(sorted_scores)

            result = self._and_docs(query)
            if result:
                final_scores = self._score(result, query)
                sorted_scores = self._sorting(final_scores)
                return self._build_results(sorted_scores)
                 

            result = self._or_docs(query)
            if result:
                final_scores = self._score(result, query)
                sorted_scores = self._sorting(final_scores)
                return self._build_results(sorted_scores)
                
            else:
                return []

        result = self._and_docs(query)
        if result:
            final_scores = self._score(result, query)
            sorted_scores = self._sorting(final_scores)
            return self._build_results(sorted_scores)

        result = self._or_docs(query)
        if result:
            final_scores = self._score(result, query)
            sorted_scores = self._sorting(final_scores)
            return self._build_results(sorted_scores)
       
        else:
            return []

    def _get_document(self, doc_id):
        if 1 <= doc_id <= len(self.documents):
            document = self.documents[doc_id - 1]
            return document
        return None


@dataclass
class SearchResult:
    doc_id: int
    score: int
    title: str
    url: str




query = input("Enter your query: ")


result = set(int(doc_id) for doc_id in index.get(query_words[0], {})) 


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