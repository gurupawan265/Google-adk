from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

def get_current_time(timezone: str) -> dict:
    """
    Get the current date and time in a given time zone.

    Args:
        timezone: An IANA time zone name.
                  Examples: Asia/Kolkata, America/New_York,
                  Europe/London, Asia/Tokyo.

    Returns:
        A dictionary containing date, time, weekday and timezone.
    """

    try:
        now = datetime.now(ZoneInfo(timezone))

        return {
            "status": "success",
            "timezone": timezone,
            "date": now.strftime("%d %B %Y"),
            "time": now.strftime("%I:%M:%S %p"),
            "weekday": now.strftime("%A")
        }

    except ZoneInfoNotFoundError:
        return {
            "status": "error",
            "error_message": (
                f"Unknown time zone: {timezone}. "
                "Use a valid IANA time zone, "
                "such as Asia/Kolkata."
            )
        }


root_agent = Agent(
    name="world_clock_agent",
    model=LiteLlm(model="groq/openai/gpt-oss-120b"),
    description="An agent that provides current date and time "
                "for cities across the world.",
    instruction="""
    You are a helpful World Clock Assistant.

    Your responsibilities:
    1. Provide the current date and time for any requested location.
    2. Use the get_current_time tool whenever the user asks
       for the current time or date.
    3. Use valid IANA time zone names.
    4. If the user asks about multiple cities, call the tool
       for each city's time zone.
    5. Present the results in a clear and readable format.
    6. Never guess or fabricate the current time.
    7. If a timezone is invalid, explain the error.

    Common time zones:
    India: Asia/Kolkata
    New York: America/New_York
    London: Europe/London
    Tokyo: Asia/Tokyo
    Dubai: Asia/Dubai
    Sydney: Australia/Sydney
    """,
    tools=[get_current_time]
)
