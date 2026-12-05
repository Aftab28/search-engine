from search import SearchEngine

engine = SearchEngine("mini_index.json","mini_document.json")


def main():
    while True:
        query =  input("Enter your search query: ")
        if query.lower().strip() in ("q", "quit"):
            break

        if not query.strip():
            print("Please enter your search query: ")
            continue

        result = engine.search(query)
        if not result:
            print("No results found.")
            print("Please try another search")
            continue
    
        for item in result[:10]:
            print(f"Score: {item.score = :.3f}")
            # print(f"doc_id: {item.doc_id}")
            print(f"Title: {item.title}")
            print(f"Url: {item.url}")
            print("-" * 50)

if __name__ == "__main__":
    main()