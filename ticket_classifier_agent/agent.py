import os
import sys

from typing import Literal
from pydantic import BaseModel, Field
from google.adk import Agent
from google.adk.models.lite_llm import LiteLlm
from dotenv import load_dotenv
load_dotenv()

class Ticket(BaseModel):
    category: Literal["refund", "technical", "course_query", "payment", "other"] = Field(
        description="The main topic of the student's message"
    )
    urgency: Literal["low", "medium", "high"] = Field(
        description="high = blocked right now or upset; medium = needs help soon; low = general question"
    )
    needs_human: bool = Field(
        description="True if a human must handle this: money disputes, anger, or anything unclear"
    )
model = LiteLlm(
    model="openrouter/nvidia/nemotron-3.5-super-vl:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)
root_agent = Agent(
    name="ticket_classifier",
    model=model,
    description="Classifies CampusX support messages into tickets.",
    instruction="""You classify support messages sent by CampusX students.
Read the message and fill in the ticket.
Be conservative: if money, anger or confusion is involved, set needs_human to true.""",
    output_schema=Ticket,
    output_key="ticket",
)