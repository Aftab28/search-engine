from search import SearchEngine

engine = SearchEngine("mini_index.json", "mini_document.json")

result = engine._score({1,2,3}, ["zzzzqq"])
print(result)