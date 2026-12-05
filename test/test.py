# from search import SearchEngine
from TFIDF_ranker import TF_IDF

calculation = TF_IDF()
# engine = SearchEngine("mini_index.json", "mini_document.json")

# # result = engine._score({1,2,3}, ["zzzzqq"])
# # print(result)

# result2 = score.BM25_TermScore()

def _score(self, result:set, words:list):
            scores = {}
            words = set(words)
            for doc_id in result:
                scores = 0
                for word in words:
                    L = self.doc_lengths.get((doc_id), 0)
                    A = self.avg_doc_length
                    N = self.num_doc
                    df = len(self.index.get(word), {})
                    count = self.index.get((word), {}).get((doc_id), {}).get("count", 0)
                    score += calculation.BM25_TermScore(count, L, A, N, df)
                scores[doc_id] = score
            return scores