from search import SearchEngine
from TFIDF_ranker import TF_IDF

score = TF_IDF()
engine = SearchEngine("index.json", "docu.json")

# result = engine._score({3}, ["machine","learning"])
# print(result)

result2 = engine.search("machine learning")
print(result2)