from google.adk.agents.llm_agent import Agent
from google.adk.code_executors import BuiltInCodeExecutor

root_agent = Agent(
    model="gemini-3.5-flash",
    name="code_execution_agent",
    description="An assistant that can write and execute Python code.",
    instruction=(
        "You are a Python coding assistant. "
        "Write and execute Python code to solve mathematical problems, "
        "perform calculations, analyze data, and solve programming tasks. "
        "Explain the code and its output clearly to the user."
    ),
    code_executor=BuiltInCodeExecutor(),
)