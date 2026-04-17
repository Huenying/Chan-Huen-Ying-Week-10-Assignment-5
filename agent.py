import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_API_BASE_URL", "https://api.deepseek.com/v1")
)


def analyze_competitor(company: str, industry: str = "Technology", num_insights: int = 5) -> str:
    """Simple AI agent that returns a clean Markdown business report."""

    prompt = f"""
You are an expert competitive intelligence analyst for business strategy.

Company to analyze: {company}
Industry: {industry}
Number of key insights requested: {num_insights}

Create a professional, concise report in clean Markdown format with exactly these sections:

## Company Overview
## SWOT Analysis
## Market Positioning
## Actionable Recommendations

Use bullet points and keep the total length reasonable but informative.
Focus on real business value and strategy."""


    try:
        response = client.chat.completions.create(
            model="deepseek-chat",           
            messages=[
                {"role": "system", "content": "You are a professional business strategy consultant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1200
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"**Agent Error:** {str(e)}\n\nPlease check your Deepseek API key in the .env file."