from ddgs import DDGS

def web_search(query):

    search_results = []

    with DDGS() as ddgs:

        results = ddgs.text(query, max_results=3)

        for r in results:
            search_results.append(r["body"])

    return "\n".join(search_results)