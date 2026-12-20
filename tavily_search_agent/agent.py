
from google.adk.agents.llm_agent import Agent
from google.adk.tools.langchain_tool import LangchainTool
from langchain_tavily import TavilySearch
from google.adk.models.lite_llm import LiteLlm

# 1. Initialize Tavily Search
tavily_search = TavilySearch(
    max_results=5,
    topic="general",
)

# 2. Wrap Tavily tool for ADK
tavily_tool = LangchainTool(tool=tavily_search)

# 3. Create Groq-powered ADK agent
root_agent = Agent(
    model=LiteLlm(model="groq/openai/gpt-oss-120b"),
    name="root_agent",
    description="A helpful assistant that can search the web.",
    instruction=(
        "Answer user questions accurately. "
        "Use the Tavily search tool when you need current information "
        "or need to verify facts. "
        "Base your answers on the search results."
    ),
    tools=[tavily_tool],
)
