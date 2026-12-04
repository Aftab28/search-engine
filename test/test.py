from TFIDF_ranker import TF_IDF

test = TF_IDF()

result, df = test._IDF("download", 100)
print(df)
print(result)