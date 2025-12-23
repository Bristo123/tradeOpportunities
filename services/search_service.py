from duckduckgo_search import DDGS

async def fetch_sector_news(sector: str):
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(f"{sector} sector India market news", max_results=5):
            results.append(r["body"])
    return results
