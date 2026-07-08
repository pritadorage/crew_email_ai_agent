from crewai import Agent
from tools.sentiment_tool import analyze_sentiment

sentiment_agent = Agent(
    role="Sentiment Analyzer",

    goal="""
    Detect emotional tone and urgency
    from customer emails
    """,

    backstory="""
    You are an expert in customer emotion analysis.
    You identify frustration, urgency, and positivity.
    """,

    verbose=True,
    # allow delegation is set to False because sentiment analysis
    # should be done by this agent only, without delegating to others.
    allow_delegation=False 
   
)