import json
import re

with open("data/frozen/index.json", "r", encoding="utf-8") as f:
    index = json.load(f)

with open("data/frozen/docu.json", "r", encoding="utf-8") as g:
    document = json.load(g)

print(len(index))
print(len(document))

# Rebuild document lengths from the original documents
rebuilt_lengths = []

for doc in document:
    text = doc["page text"].lower()
    tokens = re.sub(r"[^a-z0-9\s]", " ", text).split()
    length = len(tokens)
    rebuilt_lengths.append(length)


# Calculate document lengths from the existing index
index_lengths = [0] * len(document)

for word in index:
    for doc_id in index[word]:
        count = index[word][doc_id]["count"]
        index_lengths[int(doc_id) - 1] += count


# Compare both lists
differing = 0

for i in range(len(document)):
    if rebuilt_lengths[i] != index_lengths[i]:
        differing += 1


print("Documents whose length differs:", differing, "of", len(document))
print("Total tokens (index / rebuild):", sum(index_lengths), "/", sum(rebuilt_lengths))