
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.langchain_tool import LangchainTool

from langchain_tavily import TavilySearch


# Model configuration
MODEL = LiteLlm(model="groq/openai/gpt-oss-120b")


# 1. Function tool: World Clock
def get_current_time(timezone: str) -> dict:
    """Get the current date and time in a given time zone."""

    try:
        now = datetime.now(ZoneInfo(timezone))

        return {
            "status": "success",
            "timezone": timezone,
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%H:%M"),
            "weekday": now.strftime("%A"),
        }

    except ZoneInfoNotFoundError:
        return {
            "status": "error",
            "error_message": (
                f"Unknown time zone '{timezone}'. "
                "Use an IANA name like 'Asia/Kolkata'."
            ),
        }


# 2. Third-party tool: Tavily Search
tavily_tool = LangchainTool(
    tool=TavilySearch(
        max_results=5,
        topic="general"
    )
)


# 3. Root Agent
root_agent = Agent(
    name="root_agent",

    model=MODEL,

    description=(
        "A helpful assistant that can search the web "
        "and tell the current time anywhere in the world."
    ),

    instruction="""
    You are a helpful AI assistant.

    1. Use Tavily Search for current information and web research.
    2. Use get_current_time whenever the user asks for
       the current date or time somewhere.
    3. For multiple cities, call the time tool separately
       for each timezone.
    4. Never guess or fabricate current time information.
    5. Explain errors clearly.
    6. Be accurate and concise.
    """,

    tools=[
        tavily_tool,
        get_current_time
    ]
)
