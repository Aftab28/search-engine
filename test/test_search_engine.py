from search import SearchEngine

test = SearchEngine("index.json","docu.json")

result = test._score({1, 2}, ["the"])

print(result)