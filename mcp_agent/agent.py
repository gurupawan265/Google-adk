
import os
from pathlib import Path

from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import (
    StdioConnectionParams,
    StreamableHTTPConnectionParams,
)
from mcp import StdioServerParameters

# Load environment variables
load_dotenv()

# Create the files directory
folder = Path(__file__).parent.joinpath("files").resolve()
folder.mkdir(exist_ok=True)

github_token = os.getenv("GITHUB_TOKEN")
if not github_token:
    raise ValueError("Add GITHUB_TOKEN to your .env file.")

# Configure OpenRouter model
model = LiteLlm(
    model="openrouter/nvidia/nemotron-3.5-super-vl:free",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

# Create ADK agent
root_agent = Agent(
    name="github_publisher",
    model=model,
    description="An agent that manages files using MCP.",
    instruction=f"""
   You have access to filesystem and GitHub MCP servers.
Use their tools to manage local files and handle GitHub workflows.
Local files are located in {folder}. Use absolute paths for filesystem operations.
""",
    tools=[
        McpToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="npx",
                    args=[
                        "-y",
                        "@modelcontextprotocol/server-filesystem",
                        str(folder),
                    ],
                )
            )
        ),
          # Github MCP Server
        McpToolset(
            connection_params=StreamableHTTPConnectionParams(
                url="https://api.githubcopilot.com/mcp/",
                headers={
                    "Authorization": f"Bearer {github_token}",
                }
                 )
        )
    ]
)
