from google.adk.agents import Agent
from google.adk.tools import google_search
from google.adk.tools.agent_tool import AgentTool

google_cloud_docs_search = Agent(
    model="gemini-2.5-flash",
    name="search_agent",
    description=(
        "A specialized agent to search Google Cloud documentation."
    ),
    instruction="""
    You're a specialist in finding answers in the Google Cloud Documentation. Only consider results under the Google Cloud Documentation domain cloud.google.com
    """,
    tools=[google_search],
)

docs_agent_tool = AgentTool(google_cloud_docs_search)
