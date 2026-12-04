from math import log as ln
from search import DocumentStore

document = DocumentStore("index.json","docu.json")

class TF_IDF:
    def _IDF(self, word, N):
        self.N = N
        df = len(document.index.get((word), {}))
        score = ln((N + 1) / (df + 1)) + 1 #unknown word has no contribution as its tf is 0 hence, idf becomes insignificant
        return score, df