from duckduckgo_search import DDGS

def fetch_sector_news(sector):

    query = f"{sector} sector India market news"
    results = []

    try:
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=5):
                results.append(r["body"])
    except:
        results.append("No news data available")

    return results