from tools.web_search import WebSearch

search = WebSearch()

results = search.search("Who is the CEO of Microsoft?")

for result in results:
    print("=" * 50)
    print(result["title"])
    print(result["url"])
    print(result["content"])