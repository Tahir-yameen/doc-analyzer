from agents import Agent
from my_config.gemini_config import MODEL

agent = Agent(
    name="Alpha",
    instructions="You are a helpfull assistant, Explain in detail.",
    model=MODEL
)
