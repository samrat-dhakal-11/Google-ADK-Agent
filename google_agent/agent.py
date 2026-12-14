from google.adk.agents.llm_agent import Agent
from google.adk.tools.google_search_tool import google_search

root_agent = Agent(
    model='gemini-3.1-flash-lite',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction=(
        "Answer question accurately"
        "Use Google search when you need current information or need to verify facts"       
                 ),
    tools=[google_search]
)
