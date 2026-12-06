import json
import importlib
from text_utils import Tokinization
from dataclasses import dataclass
from text_utils import Cleaning
from TFIDF_ranker import TF_IDF

calculation = TF_IDF()
clean = Cleaning()
token = Tokinization()

@dataclass
class SearchResult:
    doc_id: int
    score: float
    title: str
    url: str
    docs: list

class DocumentStore:

    def __init__(self, index_path, documents_path):
        with open(index_path, "r", encoding="utf-8") as f:
            self.index = json.load(f)
    
        with open(documents_path, "r", encoding="utf-8") as g:
            self.documents = json.load(g)


    def get_document(self, doc_id:set): #ids start at 1 and equal position - 1 not + 1
        if 1 <= doc_id <= len(self.documents):
            document = self.documents[doc_id - 1]
            return document
        return None


    def _build_results(self, sorted_scores:tuple):
        results = []
        for doc_id, final_scores in sorted_scores:
            document = self.get_document(doc_id)
    
            if document is None:
                continue
    
            result = SearchResult(
                doc_id = doc_id,
                score = final_scores,
                title = document["page title"],
                url = document["url"],
                docs = sorted_scores

            )
    
            results.append(result)
        return results
    
class SearchEngine(DocumentStore):

    def __init__(self, index_path, documents_path):
        super().__init__(index_path, documents_path)
        self.num_doc = len(self.documents) # N of IDF
        self.doc_lengths = {}
        self.avg_doc_length = 0

        for word in self.index:
            for doc_id in self.index[word]:
                count = self.index[word][doc_id].get("count", 0)
                self.doc_lengths[int(doc_id)] = self.doc_lengths.get(int(doc_id), 0) + count
        avg = 0
        for doc_id in self.doc_lengths:
            avg += self.doc_lengths[doc_id]

        if not self.num_doc:
            self.avg_doc_length = 0
        else:
            self.avg_doc_length = avg / self.num_doc

    def _and_docs(self, words:list):
        result = set()
        if not words:
            return result
        
        # empty set is returned for no word existence
        result = set(int(doc_id) for doc_id in self.index.get(words[0], {}))
        for word in words[1:]:
            result &= set(int(doc_id) for doc_id in self.index.get(word, {}))
        return self._score(result, words)

    def _or_docs(self, words:list):
        result = set()
        if not words:
            return result
        
        # empty set is returned for no word existence
        for word in words:
            result |= set(int(doc_id) for doc_id in self.index.get(word, {}))
        return self._score(result, words)

    def _score(self, result:set, words:list):
            scores = {}
            words = set(words)
            for doc_id in result:
                score = 0
                for word in words:
                    L = self.doc_lengths.get((doc_id), 0)
                    A = self.avg_doc_length
                    N = self.num_doc
                    df = len(self.index.get((word), {}))
                    count = self.index.get((word), {}).get(str(doc_id), {}).get("count", 0)
                    score += calculation.BM25_TermScore(count, L, A, N, df)
                scores[doc_id] = score
            return scores

    # TF - IDF
    # def _score(self, result:set, words:list):
    #     scores = {}
    #     words = set(words)
    #     for doc_id in result:
    #         score = 0
    #         for word in words:
    #             df = len(self.index.get((word), {}))
    #             count = self.index.get((word), {}).get(str(doc_id), {}).get("count", 0)
    #             score += (calculation.TF(count) * calculation._IDF(self.num_doc, df)) 
    #         scores[doc_id] = score
    #     return scores
    
    # Normal Scorer
    # def _score(self, result:set, words:list):
    #     scores = {}
    #     for doc_id in result:
    #         score = 0
    #         for word in words:
    #             score += self.index.get(word, {}).get(str(doc_id), {}).get("count", 0)
    #         scores[doc_id] = score
    #     return scores

    def _sorting(self, scores:tuple):
        sorted_result = sorted(scores.items(), key=lambda x: (-x[1], x[0]))
        return sorted_result
    

    def _phrase_docs(self, words:list):
        if not words:
            return {}
        
        matching_id = {}
        same_document = self._and_docs(words)
        for doc_id in same_document:
            positions = []
        
            for word in words:
                pos = self.index.get(word, {}).get(str(doc_id), {}).get("positions", [])
                positions.append(set(pos))
        
            phrase_count = 0 
            for start_pos in positions[0]:
                boolean_result = all(start_pos + word_index in word_positions for word_index, word_positions in enumerate(positions))
                if boolean_result:
                    phrase_count+= 1
            if phrase_count > 0:
                matching_id[doc_id] = phrase_count         
        return matching_id
    
    def search_result(self, scores):
        sorted_scores = self._sorting(scores)
        return self._build_results(sorted_scores)

    def search(self, query:str):
        query, is_phrase = clean.is_phrase_detection(query)
        words = token.tokinize(query)
        if not words:
            return []

        if is_phrase:
            strategies = [
                lambda: self._phrase_docs(words),
                lambda: self._and_docs(words),
                lambda: self._or_docs(words)
            ]

        else:
            strategies = [
                lambda: self._and_docs(words),
                lambda: self._or_docs(words)
            ]

        for strategy in strategies:
            scores =  strategy()

            if scores:
                return self.search_result(scores)
        return []