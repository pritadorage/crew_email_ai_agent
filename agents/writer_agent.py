from crewai import Agent

writer_agent = Agent(
    role="Professional Email Writer",

    goal="""
    Write empathetic, professional,
    and context-aware email responses
    """,

    backstory="""
    You are an expert business communication writer.
    You create human-like customer responses.
    """,

    verbose=True
)