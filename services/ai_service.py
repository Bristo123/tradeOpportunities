async def analyze_sector(sector: str, news: list):
    summary = "\n".join(news)

    return f"""
## Market Overview
The {sector} sector in India is showing significant activity.

## Key Trends
- Policy support
- Rising domestic demand
- Export opportunities

## Trade Opportunities
- Expansion in regional markets
- Increased private investments

## Risks
- Regulatory changes
- Global economic volatility

## Conclusion
The {sector} sector presents promising trade opportunities.
"""
