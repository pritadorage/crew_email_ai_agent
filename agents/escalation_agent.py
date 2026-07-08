from crewai import Agent

escalation_agent = Agent(
    role="Escalation Manager",

    goal="""
    Escalate angry or urgent customer emails
    """,

    backstory="""
    You identify severe customer issues
    requiring immediate human attention.
    """,

    verbose=True
)