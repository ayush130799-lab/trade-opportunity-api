from groq import Groq

client = Groq(api_key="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")

def generate_analysis(sector, news):

    prompt = f"""
    Analyze the {sector} sector in India using the following news:

    {news}

    Generate a markdown report with:

    # Sector Overview
    # Market Trends
    # Trade Opportunities
    # Risks
    # Conclusion
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content