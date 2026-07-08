import os

from dotenv import load_dotenv
from pathlib import Path

from crewai import Task, Crew

from agents.sentiment_agent import sentiment_agent
from agents.search_agent import search_agent
from agents.rag_agent import rag_agent
from agents.writer_agent import writer_agent
from agents.escalation_agent import escalation_agent

from tools.sentiment_tool import analyze_sentiment
from tools.search_tool import web_search
from tools.rag_tool import search_company_knowledge

#load_dotenv()
load_dotenv(Path(__file__).parent / ".env")

# SAMPLE EMAIL
email = """
Hello HR Team,

I have applied sick leave and emergency leave 2 weeks back. Still those are pending. 
Can you please confirm who is responsible for approving those and when can I expect the approval? 
I can see time log differences in system due to those and i am getting notifciation of it regularly. 

Thanks

"""

# -----------------------------------
# SENTIMENT ANALYSIS
# -----------------------------------

sentiment = analyze_sentiment(email)

print("\nSentiment:", sentiment)

# -----------------------------------
# WEB SEARCH
# -----------------------------------

search_result = web_search(
    "latest employee leave policy best practices"
)

print("\nWeb Search Result:\n")
print(search_result)

# -----------------------------------
# RAG SEARCH
# -----------------------------------

rag_result = search_company_knowledge(email)

print("\nRAG Result:\n")
print(rag_result)

# -----------------------------------
# ESCALATION LOGIC
# -----------------------------------

escalation_note = ""

if sentiment == "negative":

    escalation_note = """
    This email should be treated as HIGH PRIORITY
    and escalated to human support.
    """

# -----------------------------------
# TASKS
# -----------------------------------

sentiment_task = Task(
    description=f"""
    Analyze customer emotion in this email:

    {email}
    """,

    expected_output="""
    Sentiment category and urgency level
    """,

    agent=sentiment_agent
)

rag_task = Task(
    description=f"""
    Retrieve company policy relevant
    to this customer email:

    {email}

    Context:
    {rag_result}
    """,

    expected_output="""
    Relevant company knowledge
    """,

    agent=rag_agent
)

search_task = Task(
    description=f"""
    Search latest employee leave policy
    best practices.

    Search Results:
    {search_result}
    """,

    expected_output="""
    Latest policy recommendations
    """,

    agent=search_agent
)

write_task = Task(
    description=f"""
    Generate professional customer email response.

    Customer Email:
    {email}

    Sentiment:
    {sentiment}

    Company Knowledge:
    {rag_result}

    Web Search Information:
    {search_result}

    Escalation:
    {escalation_note}

    Requirements:
    - Be empathetic
    - Be professional
    - Mention leave policy information
    - Mention escalation if needed
    - Keep tone human-like
    """,

    expected_output="""
    Final professional email response
    """,

    agent=writer_agent
)

# -----------------------------------
# CREATE CREW
# -----------------------------------

crew = Crew(
    agents=[
        sentiment_agent,
        search_agent,
        rag_agent,
        escalation_agent,
        writer_agent
    ],

    tasks=[
        sentiment_task,
        rag_task,
        search_task,
        write_task
    ],

    verbose=True
)

# -----------------------------------
# RUN CREW
# -----------------------------------

result = crew.kickoff()

print("\n\nFINAL RESPONSE:\n")
print(result)